import json
import sqlite3
import time

DB = "jobs.db"


def _conn():
    c = sqlite3.connect(DB)
    c.execute("CREATE TABLE IF NOT EXISTS jobs (id INTEGER PRIMARY KEY, payload TEXT, status TEXT, locked_at REAL, attempts INTEGER DEFAULT 0)")
    return c


def enqueue(payload):
    with _conn() as c:
        c.execute("INSERT INTO jobs (payload, status) VALUES (?, 'new')", (json.dumps(payload),))


def claim():
    """Atomically claim the oldest new job; jobs locked >300s ago are re-claimable."""
    with _conn() as c:
        row = c.execute(
            "SELECT id, payload FROM jobs WHERE status='new' OR (status='running' AND locked_at < ?) ORDER BY id LIMIT 1",
            (time.time() - 300,),
        ).fetchone()
        if not row:
            return None
        c.execute("UPDATE jobs SET status='running', locked_at=?, attempts=attempts+1 WHERE id=?", (time.time(), row[0]))
        return row[0], json.loads(row[1])


def complete(job_id):
    with _conn() as c:
        c.execute("UPDATE jobs SET status='done' WHERE id=?", (job_id,))
