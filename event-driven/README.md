# Event Driven

Kafka і ZooKeeper запускаються через Docker Compose. Сервіс `topic-init` створює топік `orders.events`. Значення `type` визначає тип події, `orderId` слугує ключем Kafka. Поля подій описані у [JSON Schema](events.schema.json).

| Сервіс | Дія |
| --- | --- |
| `orders` | Приймає `POST /orders` з `userId`, `itemId`, `qty` і публікує `OrderCreated` |
| `billing` | Отримує `OrderCreated`, обчислює демонстраційну суму `qty × 100` і публікує `PaymentCaptured` |
| `notifications` | Отримує `PaymentCaptured`, записує демонстраційне сповіщення в лог і публікує `EmailSent` |

## Запуск і перевірка

Виконуйте команди з цієї папки.

```console
docker compose up --build -d --wait
docker compose exec -T orders python -m services.smoke
docker compose logs billing notifications
docker compose down
```

Smoke-тест створює замовлення, перевіряє послідовність трьох подій, повторно публікує той самий `OrderCreated` і перевіряє, що другий `PaymentCaptured` не з’являється. `billing` зберігає оброблені ID в пам’яті впродовж роботи процесу. Після перезапуску цього процесу набір ID починається заново.

Конфігурація Kafka з ZooKeeper відповідає [довідці образів Confluent Platform 7.7](https://docs.confluent.io/platform/7.7/installation/docker/config-reference.html).
