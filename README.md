# 📒 Guestbook

Гостевая книга на FastAPI + PostgreSQL с полным путём в прод: CI, образы в ghcr.io, релизы по тегам, откат.

## Эндпоинты

- `GET /` — приветствие
- `GET /health` — статус и версия
- `GET /messages` — сообщения (новые сверху)
- `POST /messages` — `{"author": "...", "text": "..."}`

## Быстрый старт

```bash
cp .env.example .env        # задайте свой пароль в двух местах
docker compose up -d --build
curl localhost:8000/health
```

## Разработка

```bash
uv sync
uv run ruff check . && uv run ruff format --check .
uv run pytest
```

## Релизы и деплой

- Push в `main` → CI (`check`) → образ `:latest` в Packages.
- Тег `vX.Y.Z` → образ с этим тегом.
- Выкат версии: `APP_VERSION=v1.1.0 docker compose pull app && APP_VERSION=v1.1.0 docker compose up -d app`
- Откат: то же самое с предыдущим тегом. Подробности и аварийные действия: [RUNBOOK.md](RUNBOOK.md).
- История версий: [CHANGELOG.md](CHANGELOG.md).
