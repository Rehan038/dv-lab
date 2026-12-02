import pytest

from app import app, celsius_to_fahrenheit


@pytest.fixture
def client():
    app.config["TESTING"] = True
    return app.test_client()


def test_conversion_function():
    assert celsius_to_fahrenheit(0) == 32
    assert celsius_to_fahrenheit(100) == 212
    assert celsius_to_fahrenheit(-40) == -40


def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"DevOps CI/CD Demo" in response.data


def test_convert_api(client):
    response = client.get("/api/convert?c=25")
    assert response.status_code == 200
    assert response.get_json()["fahrenheit"] == 77.0


def test_convert_rejects_text(client):
    response = client.get("/api/convert?c=hot")
    assert response.status_code == 400


def test_health(client):
    response = client.get("/healthz")
    assert response.get_json()["status"] == "ok"


def test_deliberate_failure():
    assert celsius_to_fahrenheit(0) == 0
