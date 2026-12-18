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
