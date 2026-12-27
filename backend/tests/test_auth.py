import os
from datetime import datetime, timedelta, timezone
from uuid import uuid4

os.environ.setdefault("DATABASE_URL", "postgresql://user:pass@localhost:5432/test")
os.environ.setdefault("SUPABASE_JWT_SECRET", "test-secret")

import jwt
import pytest
from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

from app.auth import get_current_owner
from app.config import settings

SECRET = "test-supabase-jwt-secret-0123456789abcdef"


def make_token(
    *,
    secret: str = SECRET,
    expires_in: timedelta | None = timedelta(minutes=5),
    audience: str = "authenticated",
    sub: str | None = None,
) -> str:
    now = datetime.now(timezone.utc)
    payload = {"sub": sub or str(uuid4()), "aud": audience, "iat": now}
    if expires_in is not None:
        payload["exp"] = now + expires_in
    return jwt.encode(payload, secret, algorithm="HS256")


@pytest.fixture
def client(monkeypatch: pytest.MonkeyPatch) -> TestClient:
    monkeypatch.setattr(settings, "supabase_jwt_secret", SECRET)
    app = FastAPI()

    @app.get("/me")
    def me(owner=Depends(get_current_owner)) -> dict[str, str]:
        return {"owner": str(owner)}

    return TestClient(app)


def test_valid_token_resolves_authenticated_owner(client: TestClient) -> None:
    owner = str(uuid4())
    response = client.get("/me", headers={"Authorization": f"Bearer {make_token(sub=owner)}"})
    assert response.status_code == 200
    assert response.json() == {"owner": owner}


def test_missing_token_is_rejected(client: TestClient) -> None:
    response = client.get("/me")
    assert response.status_code == 401
    assert response.headers["WWW-Authenticate"] == "Bearer"


def test_expired_token_is_rejected(client: TestClient) -> None:
    token = make_token(expires_in=timedelta(seconds=-1))
    response = client.get("/me", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 401


@pytest.mark.parametrize(
    "token",
    [
        pytest.param(make_token(secret="otro-secreto-distinto-0123456789abcdef"), id="firma-invalida"),
        pytest.param(make_token(audience="otra"), id="audiencia-invalida"),
        pytest.param(make_token(expires_in=None), id="sin-exp"),
        pytest.param(make_token(sub="no-es-uuid"), id="sub-invalido"),
    ],
)
def test_invalid_token_is_rejected(client: TestClient, token: str) -> None:
    response = client.get("/me", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 401
