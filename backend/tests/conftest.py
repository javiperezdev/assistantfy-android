import os
from collections.abc import Callable, Generator
from datetime import datetime, timedelta, timezone
from uuid import UUID, uuid4

os.environ.setdefault("DATABASE_URL", "postgresql://user:pass@localhost:5432/test")
os.environ.setdefault("SUPABASE_URL", "https://test.supabase.co")

import jwt
import pytest
from cryptography.hazmat.primitives.asymmetric import ec
from sqlalchemy import Column, Engine, Table, Uuid, text
from sqlmodel import Session, SQLModel, create_engine

import app.auth
from app import models  

TEST_KEY_ID = "test-kid-1"
DEFAULT_TEST_DB_URL = "postgresql+psycopg://test_user:test_pass@localhost:5434/test_db"
TEST_DATABASE_URL = os.environ.get("TEST_DATABASE_URL") or os.environ.get(
    "DATABASE_URL", DEFAULT_TEST_DB_URL
)


@pytest.fixture(scope="session")
def ec_private_key() -> ec.EllipticCurvePrivateKey:
    """Generate the valid EC P-256 signing key pair for tests."""
    return ec.generate_private_key(ec.SECP256R1())


@pytest.fixture(scope="session")
def other_ec_private_key() -> ec.EllipticCurvePrivateKey:
    """Generate an untrusted EC P-256 signing key pair for negative tests."""
    return ec.generate_private_key(ec.SECP256R1())


@pytest.fixture
def mock_jwks(
    monkeypatch: pytest.MonkeyPatch,
    ec_private_key: ec.EllipticCurvePrivateKey,
) -> None:
    """Mock app.auth._get_jwk_client to serve only the test EC public key."""
    public_key = ec_private_key.public_key()

    class _FakeSigningKey:
        def __init__(self, key: ec.EllipticCurvePublicKey) -> None:
            self.key = key

    class _FakeJWKClient:
        def get_signing_key_from_jwt(self, token: str) -> _FakeSigningKey:
            header = jwt.get_unverified_header(token)
            if header.get("kid") != TEST_KEY_ID:
                raise jwt.PyJWKClientError("Unknown kid")
            return _FakeSigningKey(public_key)

    monkeypatch.setattr(app.auth, "_get_jwk_client", lambda _jwks_url: _FakeJWKClient())


@pytest.fixture
def make_token(ec_private_key: ec.EllipticCurvePrivateKey) -> Callable[..., str]:
    """Build an ES256 JWT matching Supabase asymmetric signing."""

    def _make_token(
        sub: UUID | str | None = None,
        *,
        expires_in: timedelta | None = timedelta(minutes=5),
        audience: str = "authenticated",
        private_key: ec.EllipticCurvePrivateKey | None = None,
        kid: str = TEST_KEY_ID,
    ) -> str:
        now = datetime.now(timezone.utc)
        payload: dict[str, object] = {
            "sub": str(sub) if sub is not None else str(uuid4()),
            "aud": audience,
            "iat": now,
        }
        if expires_in is not None:
            payload["exp"] = now + expires_in
        signing_key = ec_private_key if private_key is None else private_key
        return jwt.encode(
            payload,
            signing_key,
            algorithm="ES256",
            headers={"kid": kid},
        )

    return _make_token


@pytest.fixture
def auth_headers(make_token: Callable[..., str]) -> Callable[..., dict[str, str]]:
    """Build an Authorization Bearer header using make_token."""

    def _auth_headers(sub: UUID | str | None = None, **kwargs: object) -> dict[str, str]:
        return {"Authorization": f"Bearer {make_token(sub, **kwargs)}"}

    return _auth_headers


@pytest.fixture(scope="session")
def db_engine() -> Generator[Engine, None, None]:
    """Create schema once per test session and tear it down at the end."""
    engine = create_engine(TEST_DATABASE_URL)

    with engine.begin() as conn:
        # Supabase manages auth.users in production; stub it for tests so FKs work.
        conn.execute(text("CREATE SCHEMA IF NOT EXISTS auth"))
    if "auth.users" not in SQLModel.metadata.tables:
        Table(
            "users",
            SQLModel.metadata,
            Column("id", Uuid, primary_key=True),
            schema="auth",
        )
    SQLModel.metadata.create_all(engine)

    try:
        yield engine
    finally:
        SQLModel.metadata.drop_all(engine)
        with engine.begin() as conn:
            conn.execute(text("DROP SCHEMA IF EXISTS auth CASCADE"))
        engine.dispose()


@pytest.fixture
def db_session(db_engine: Engine) -> Generator[Session, None, None]:
    """Provide a session wrapped in a transaction that rolls back after each test."""
    with db_engine.connect() as connection:
        transaction = connection.begin()
        with Session(bind=connection, join_transaction_mode="create_savepoint") as session:
            yield session
        transaction.rollback()


@pytest.fixture
def seed_auth_user(db_session: Session) -> Callable[[UUID], UUID]:
    """Insert a stub row into auth.users inside the current test transaction."""

    def _seed(user_id: UUID) -> UUID:
        db_session.exec(
            text("INSERT INTO auth.users (id) VALUES (:id) ON CONFLICT DO NOTHING"),
            params={"id": str(user_id)},
        )
        db_session.flush()
        return user_id

    return _seed
