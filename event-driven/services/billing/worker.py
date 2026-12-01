from services.broker import consume, producer, publish, timestamp


def run():
    publisher = producer()
    processed_orders = set()

    def capture(event):
        order_id = event["orderId"]
        if order_id in processed_orders:
            print(f"Duplicate OrderCreated ignored: {order_id}")
            return

        amount = event["qty"] * 100
        publish(publisher, {
            "type": "PaymentCaptured",
            "orderId": order_id,
            "amount": amount,
            "ts": timestamp(),
        })
        processed_orders.add(order_id)
        print(f"PaymentCaptured: {order_id}, amount={amount}")

    consume("billing", "OrderCreated", capture)


if __name__ == "__main__":
    run()
