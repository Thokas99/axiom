import time

from queue.sqlite_queue import claim, complete


def run(handler, poll=1.0):
    while True:
        job = claim()
        if job is None:
            time.sleep(poll)
            continue
        job_id, payload = job
        handler(payload)
        complete(job_id)
