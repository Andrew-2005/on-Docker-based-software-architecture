from services.broker import consume, producer, publish, timestamp


def run():
    publisher = producer()

    def notify(event):
        order_id = event["orderId"]
        recipient = "student@example.com"
        print(f"EmailSent: {order_id}, to={recipient}")
        publish(publisher, {
            "type": "EmailSent",
            "orderId": order_id,
            "to": recipient,
            "ts": timestamp(),
        })

    consume("notifications", "PaymentCaptured", notify)


if __name__ == "__main__":
    run()
