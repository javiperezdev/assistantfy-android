from collections.abc import Callable, Generator
from datetime import timedelta
from uuid import UUID, uuid4

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session

from app.db import get_session
from app.main import app

pytestmark = pytest.mark.db


@pytest.fixture
def client(db_session: Session, mock_jwks: None) -> Generator[TestClient, None, None]:
    def override_get_session() -> Generator[Session, None, None]:
        yield db_session

    app.dependency_overrides[get_session] = override_get_session
    try:
        yield TestClient(app)
    finally:
        app.dependency_overrides.clear()


def test_missing_or_expired_token_returns_401(
    client: TestClient, auth_headers: Callable[..., dict[str, str]]
) -> None:
    assert client.get("/business").status_code == 401

    owner = uuid4()
    expired_response = client.get(
        "/business",
        headers=auth_headers(owner, expires_in=timedelta(seconds=-1)),
    )
    assert expired_response.status_code == 401


def test_owner_without_business_returns_404(
    client: TestClient, auth_headers: Callable[..., dict[str, str]]
) -> None:
    owner = uuid4()
    response = client.get("/business", headers=auth_headers(owner))
    assert response.status_code == 404


def test_two_owners_do_not_share_businesses(
    client: TestClient,
    seed_auth_user: Callable[[UUID], UUID],
    auth_headers: Callable[..., dict[str, str]],
) -> None:
    owner_a = seed_auth_user(uuid4())
    owner_b = seed_auth_user(uuid4())

    res_a = client.post(
        "/business",
        json={"name": "Business A"},
        headers=auth_headers(owner_a),
    )
    assert res_a.status_code == 201

    res_b = client.post(
        "/business",
        json={"name": "Business B"},
        headers=auth_headers(owner_b),
    )
    assert res_b.status_code == 201

    get_a = client.get("/business", headers=auth_headers(owner_a))
    get_b = client.get("/business", headers=auth_headers(owner_b))
    assert get_a.status_code == 200
    assert get_a.json()["name"] == "Business A"
    assert get_b.status_code == 200
    assert get_b.json()["name"] == "Business B"

    other_owner_res = client.get(f"/business/{owner_a}", headers=auth_headers(owner_b))
    assert other_owner_res.status_code == 403
