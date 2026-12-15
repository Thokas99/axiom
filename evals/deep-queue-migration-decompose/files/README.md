# jobs-service

Invoices and email digests are processed by workers that poll a sqlite `jobs`
table (queue/sqlite_queue.py). Three worker processes run on one VM in
production; billing.py and a nightly digest script enqueue jobs. Handlers are
not guaranteed idempotent.
