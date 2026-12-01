# Hexagonal

Ядро `core/` містить модель замовлення, порт `OrderRepository` та сценарії створення й отримання. `config/main.py` підключає до ядра HTTP та один із двох адаптерів зберігання. Обидва адаптери реалізують той самий порт. Дані PostgreSQL і CSV зберігаються у своїх Docker volumes.

## Запуск і перевірка

Виконуйте команди з цієї папки. Compose за замовчуванням вибирає `REPO_ADAPTER=db`.

```console
docker compose up --build -d --wait
python ../smoke.py hexagonal
```

Для перевірки CSV скопіюйте `.env.example` у `.env` і встановіть `REPO_ADAPTER=file`. Повторіть запуск і smoke-тест. Повернути PostgreSQL можна значенням `REPO_ADAPTER=db`. У режимі `file` записи лежать у `/data/orders.csv` з колонками `id,sku,qty`.

```console
docker compose up -d --wait
python ../smoke.py hexagonal
docker compose down
```

Smoke-тест створює замовлення через `POST /orders` та отримує його через `GET /orders/{id}`. Запит невідомого ID повертає 404.

## Юніт тести ядра

```console
python -m pip install -r requirements-test.txt
python -m pytest -q
```
