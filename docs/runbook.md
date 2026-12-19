# Runbook

## Як запустити

```bash
docker run -d --rm --name tracker -p 8000:8000 ghcr.io/herasymchuk-15/engineering-culture-2026-herasymchuk:v0.1.0
```

Для `v0.1.1` (обов'язковий `APP_ENV`):

```bash
docker run -d --rm --name tracker -p 8000:8000 -e APP_ENV=production ghcr.io/herasymchuk-15/engineering-culture-2026-herasymchuk:v0.1.1
```

## Як перевірити, що сервіс живий

```bash
curl -s [http://127.0.0.1:8000/health](http://127.0.0.1:8000/health)
```

Очікувана відповідь (для `v0.1.0`):

```json
{"status":"ok","version":"0.1.0"}
```

## Де логи

```bash
docker logs -f tracker
```

Для перегляду останніх 50 рядків без блокування термінала:

```bash
docker logs --tail 50 tracker
```

## Як відкотити реліз

Зупинити поточний контейнер і підняти попередній стабільний образ `v0.1.0`:

```bash
docker stop tracker && docker run -d --rm --name tracker -p 8000:8000 ghcr.io/herasymchuk-15/engineering-culture-2026-herasymchuk:v0.1.0
```

Повний розбір інциденту, таймінг і перевірка `v0.1.1` — у [docs/rollback.md](rollback.md).

## Метрики і перевірка стану

- Стан і лічильники запитів: `curl -s http://127.0.0.1:8000/metrics`
- Швидка перевірка доступності (код виходу `0` = живий): `python3 tools/healthcheck.py http://127.0.0.1:8000`
- Структуровані JSON-логи пишуться в stdout (локально — у файл, наприклад `service2.log`, або через `docker logs -f tracker`). Помилки шукаються за `grep '"level": "error"' service2.log` або `grep '"status": 404' service2.log`.

## Якщо сервіс почав віддавати 500

1. Перевірити кількість `500` у метриках:

```bash
curl -s [http://127.0.0.1:8000/metrics](http://127.0.0.1:8000/metrics)
```

2. Знайти першу і останні помилки `500` та назву винятку в JSON-логах:

```bash
grep '"status": 500' incident.log | head -n 5
grep -c '"status": 500' incident.log
```

3. Зупинити шкоду: відкотити останню зміну в `main` або перезапустити попередній стабільний образ `v0.1.0` (див. [docs/rollback.md](rollback.md)), а потім перевірити стан:

```bash
python3 tools/healthcheck.py [http://127.0.0.1:8000](http://127.0.0.1:8000)
```
