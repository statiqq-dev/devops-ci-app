# devops-ci-app

Учебное Flask-приложение с маршрутами `/` и `/health`.

В Pull Request GitHub Actions запускает линтинг, pytest, сборку и smoke-test.
После обновления `main` успешный запуск также публикует образ в GHCR с тегами SHA и `latest`.
