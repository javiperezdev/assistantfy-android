from collections.abc import Callable
from datetime import timedelta
from uuid import uuid4

import pytest
from cryptography.hazmat.primitives.asymmetric import ec
from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

from app.auth import get_current_owner


@pytest.fixture
def client(mock_jwks: None) -> TestClient:
    app = FastAPI()

    @app.get("/me")
    def me(owner=Depends(get_current_owner)) -> dict[str, str]:
        return {"owner": str(owner)}

    return TestClient(app)


def test_valid_token_resolves_authenticated_owner(
    client: TestClient, auth_headers: Callable[..., dict[str, str]]
) -> None:
    owner = str(uuid4())
    response = client.get("/me", headers=auth_headers(owner))
    assert response.status_code == 200
    assert response.json() == {"owner": owner}


def test_missing_token_is_rejected(client: TestClient) -> None:
    response = client.get("/me")
    assert response.status_code == 401
    assert response.headers["WWW-Authenticate"] == "Bearer"


def test_expired_token_is_rejected(
    client: TestClient, auth_headers: Callable[..., dict[str, str]]
) -> None:
    response = client.get("/me", headers=auth_headers(expires_in=timedelta(seconds=-1)))
    assert response.status_code == 401


@pytest.mark.parametrize(
    "token_kwargs",
    [
        pytest.param({"use_other_key": True}, id="invalid-signature"),
        pytest.param({"audience": "other"}, id="invalid-audience"),
        pytest.param({"expires_in": None}, id="missing-exp"),
        pytest.param({"sub": "not-a-uuid"}, id="invalid-sub"),
    ],
)
def test_invalid_token_is_rejected(
    client: TestClient,
    auth_headers: Callable[..., dict[str, str]],
    other_ec_private_key: ec.EllipticCurvePrivateKey,
    token_kwargs: dict[str, object],
) -> None:
    kwargs = dict(token_kwargs)
    if kwargs.pop("use_other_key", False):
        kwargs["private_key"] = other_ec_private_key
    response = client.get("/me", headers=auth_headers(**kwargs))
    assert response.status_code == 401


def test_unknown_kid_is_rejected(
    client: TestClient, auth_headers: Callable[..., dict[str, str]]
) -> None:
    response = client.get("/me", headers=auth_headers(kid="unknown-kid"))
    assert response.status_code == 401
