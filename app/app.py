"""Учебный HTTP-сервис для демонстрации CI/CD."""

from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/health")
def health():
    """Проверяет доступность приложения."""
    return jsonify(status="ok")


@app.get("/")
def index():
    """Возвращает имя и версию приложения."""
    return jsonify(service="devops-ci-app", version="1.1.0-stropus", status="running")
