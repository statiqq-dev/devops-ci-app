"""Проверки HTTP-интерфейса Flask."""

from app.app import app


def test_health():
    """Проверяет HTTP-код и состояние сервиса."""
    with app.test_client() as client:
        response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_index():
    """Проверяет данные о версии приложения."""
    with app.test_client() as client:
        response = client.get("/")

    assert response.status_code == 200
    assert response.get_json() == {
        "service": "devops-ci-app",
        "version": "1.1.0-stropus",
        "status": "running",
    }
