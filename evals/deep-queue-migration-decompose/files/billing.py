from queue.sqlite_queue import enqueue


def schedule_invoice(customer_id):
    enqueue({"type": "invoice", "customer": customer_id})
