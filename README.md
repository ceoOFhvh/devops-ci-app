# devops-ci-app

Учебное Flask-приложение для практической работы № 10.

Цепочка CI: Pylint → pytest → Docker build → smoke-test → GHCR.

Публикация образа выполняется только из ветки main.

- health endpoint: `/health`;
- Docker image: `ghcr.io/ceoOFhvh/devops-ci-app`;
- основной workflow: `.github/workflows/ci.yml`.
