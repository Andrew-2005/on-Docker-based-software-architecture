# Layered Monolith

`presentation` приймає HTTP-запити й перетворює DTO, `application` виконує сценарії через порт `ProductRepository`, `domain` перевіряє товар, `infrastructure` зберігає його в PostgreSQL 16. `app/main.py` зв’язує шари. Під час старту API виконується SQL-міграція.

## Запуск і перевірка

Виконуйте команди з цієї папки. Compose має локальні значення за замовчуванням. Файл `.env.example` містить доступні змінні для перевизначення.

```console
docker compose up --build -d --wait
python ../smoke.py monolith
docker compose down
```

Smoke-тест перевіряє `GET /health`, створення товару через `POST /products`, його появу в `GET /products` і відхилення порожньої назви чи від’ємної ціни.

## Юніт тести

Локально в активованому віртуальному середовищі

```console
python -m pip install -r requirements.txt -r requirements-test.txt
python -m pytest -q
```

У контейнері

```console
docker build --target test -t docker-architecture-monolith-test .
docker run --rm docker-architecture-monolith-test
```
