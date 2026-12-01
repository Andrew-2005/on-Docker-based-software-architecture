# Microservices і шлюз API

`catalog`, `users` і `orders` запускаються окремими сервісами. Шлюз NGINX приймає запити клієнта, а сервіси обробляють їх зі своїми даними в пам’яті. У Compose для сервісів задано healthchecks та перезапуск після помилки.

## Запуск і перевірка

Виконуйте команди з цієї папки.

```console
docker compose up --build -d --wait
python ../smoke.py microservices
docker compose down
```

| Маршрут шлюзу | Що робить |
| --- | --- |
| `GET /catalog/items` | Повертає каталог |
| `GET /users/1` | Повертає користувача з навчальними даними |
| `POST /orders` | Приймає `userId`, `itemId`, `qty` і повертає ID |
| `GET /catalog/openapi.json`, `GET /users/openapi.json`, `GET /orders/openapi.json` | Повертає OpenAPI відповідного сервісу |

Альтернативний порт шлюзу задається через `GATEWAY_PORT`. Якщо змінюєте його, передайте той самий порт у тест через `--port`.

Файли OpenAPI у форматі YAML доступні для кожного сервісу. [catalog](services/catalog/openapi.yaml), [users](services/users/openapi.yaml), [orders](services/orders/openapi.yaml).
