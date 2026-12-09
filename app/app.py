"""Учебный HTTP-сервис для демонстрации CI/CD."""

from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/health")
def health():
    """Проверяет доступность приложения."""
    return jsonify(status="unhealthy")


@app.get("/")
def index():
    """Возвращает имя и версию приложения."""
    return jsonify(service="devops-ci-app", version="1.0.0", status="running")
