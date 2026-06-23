from fastapi.testclient import TestClient
import pytest
from app.main import app


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as test:
        yield test



def test_post(client):
    json = {"cliente": "TestClient", "nome": "Play5", "quantidade": "1"}
    response = client.post("/pedidos/", json=json)

    assert response.status_code == 201
    assert "id" in response.json()

def test_get(client):
    response = client.get("/pedidos/")

    assert response.status_code == 200
    assert type(response.json()) == list