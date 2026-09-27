import pytest
from fastapi.testclient import TestClient

from app.main import create_app
from app.services import user_service


@pytest.fixture()
def client():
    user_service.reset_state()
    app = create_app()
    with TestClient(app) as c:
        yield c
