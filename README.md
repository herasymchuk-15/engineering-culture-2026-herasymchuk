[[https://github.com/herasymchuk-15/engineering-culture-2026-herasymchuk/actions/workflows/ci.yml/badge.svg]](https://github.com/herasymchuk-15/engineering-culture-2026-herasymchuk/actions/workflows/ci.yml)

# Трекер спільних витрат

## Призначення

Веб-сервіс на FastAPI для обліку спільних витрат у невеликих компаніях — підійде для спільних поїздок із друзями, проживання в гуртожитку чи орендованій квартирі або організації спільних заходів. Сервіс дозволяє створювати, переглядати, фільтрувати, сортувати та редагувати записи про витрати через REST API, а також отримувати текстове зведення через `/summary`. Дані зберігаються в оперативній пам'яті процесу, тому сервіс не потребує окремої бази даних.

## Вимоги

- Python `3.12`
- `make`
- Docker (для запуску готового образу з релізу)
- Або браузер та акаунт GitHub для запуску в **GitHub Codespaces** (усі інструменти вже налаштовані в `.devcontainer/`)

## Запуск

Локально або в Codespaces на чистому клоні:

```bash
git clone [https://github.com/herasymchuk-15/engineering-culture-2026-herasymchuk.git](https://github.com/herasymchuk-15/engineering-culture-2026-herasymchuk.git)
cd engineering-culture-2026-herasymchuk
cp .env.example .env
# впишіть APP_ENV=local (і за потреби INTERNAL_API_KEY=...) у .env
make run
```

Перевірити, що сервіс живий:

```bash
curl [http://127.0.0.1:8000/health](http://127.0.0.1:8000/health)
```

Очікувана відповідь:

```json
{"status":"ok","version":"0.1.1"}
```

Або однією командою з готового образу в GHCR (без клонування і Python):

```bash
docker run --rm -p 8000:8000 ghcr.io/herasymchuk-15/engineering-culture-2026-herasymchuk:v0.1.0
```

## Конфігурація

Змінні оточення задаються у файлі `.env` (шаблон — `.env.example`, сам `.env` у git не комітиться) або передаються через `-e` при запуску Docker.

| Змінна | Що робить | За замовчуванням |
| --- | --- | --- |
| `APP_NAME` | Назва сервісу | `Starter Service` |
| `APP_ENV` | Середовище запуску (`local`, `production` тощо) | **обов'язкова** (без неї сервіс не стартує) |
| `APP_HOST` | Хост, на якому слухає сервіс | `127.0.0.1` |
| `APP_PORT` | Порт сервісу | `8000` |
| `APP_LOG_LEVEL` | Рівень логування (`INFO`, `DEBUG` тощо) | `INFO` |
| `APP_RELOAD` | Автоперезапуск при змінах у коді | `0` (`1` у `make run`) |
| `INTERNAL_API_KEY` | Ключ доступу до службового ендпойнта `/summary` (`X-Internal-Key`) | порожньо (`/summary` повертає `503`) |

## Тести

```bash
make test
make lint
```

У відповідь `make test` проганяє всі тести через `pytest` (усі тести мають бути зеленими, `passed`), а `make lint` перевіряє форматування і стиль через `ruff`.

## Документація

- Сайт документації (GitHub Pages): `https://herasymchuk-15.github.io/engineering-culture-2026-herasymchuk/`
- [Головна сторінка документації](docs/index.md)
- [Безпека сервісу](docs/security.md) і [Політика безпеки](SECURITY.md)
- [Звіт про відкат v0.1.1 на v0.1.0](docs/rollback.md)
- [Дефекти CI](docs/ci.md)
- [ADR 0001: стиль коду](docs/adr/0001-code-style.md)
- [ADR 0002: рефакторинг pricing](docs/adr/0002-pricing-refactoring.md)
- [Правила внеску](CONTRIBUTING.md) і [CHANGELOG](CHANGELOG.md)
