# RUNBOOK

## Проверить, что сервис жив

```bash
docker compose ps
curl localhost:8000/health      # {"status":"ok","version":"..."}
docker compose logs --tail=50 app
```

## Выкатить версию

```bash
export APP_VERSION=v1.1.0
docker compose pull app
docker compose up -d app
curl localhost:8000/health      # version должен совпасть
```

## Откатиться

Версия сломалась — вернуть предыдущий тег (смотрите CHANGELOG.md):

```bash
export APP_VERSION=v1.0.0
docker compose pull app
docker compose up -d app
curl localhost:8000/health
```

Данные в PostgreSQL лежат в volume `pgdata` и при откате не затрагиваются.

## База не стартует / приложение не видит базу

1. `docker compose ps` — у `db` должен быть статус `healthy`.
2. `docker compose logs db`.
3. Проверьте `.env`: `POSTGRES_*` не менялись после первого запуска (пароль хранится в volume).

## Чего не делать

- `docker compose down -v` — удалит volume и все сообщения.
- Не коммитить `.env`.

## Миграции схемы

Изменения схемы делаем обратно совместимыми (добавляем nullable-колонки и таблицы, не удаляем и не переименовываем). Так предыдущая версия приложения продолжает работать с новой схемой, и откат образа безопасен. Удаление или переименование колонки — в два релиза.
