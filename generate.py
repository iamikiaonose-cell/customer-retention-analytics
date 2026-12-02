import csv
import random
import sqlite3
from pathlib import Path

root = Path(__file__).resolve().parent
rng = random.Random(42)
rows = []
for i in range(1, 6001):
    cohort = (i - 1) // 1000
    plan = rng.choices(["Basic", "Standard", "Premium"], weights=[5, 3, 2])[0]
    tenure = rng.randint(1, 48)
    active = rng.choices(range(31), weights=range(31, 0, -1))[0]
    late = rng.random() < .15
    probability = (.06 + .19 * (active < 5) + .14 * late
                   + .10 * (tenure <= 3) + .04 * (plan == "Basic"))
    rows.append((i, f"2025-{cohort + 1:02d}-01", plan, tenure, active, int(late),
                 int(rng.random() < probability)))

headers = ("customer_id", "snapshot_date", "plan", "tenure_months",
           "active_days_last_30", "late_payment_last_30", "churned_next_30")
with (root / "synthetic_subscriptions.csv").open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(headers)
    writer.writerows(rows)
with sqlite3.connect(root / "churn.sqlite") as db:
    db.executescript("""
    DROP TABLE IF EXISTS subscriptions;
    CREATE TABLE subscriptions (
        customer_id INTEGER PRIMARY KEY, snapshot_date TEXT NOT NULL,
        plan TEXT NOT NULL CHECK(plan IN ('Basic', 'Standard', 'Premium')),
        tenure_months INTEGER NOT NULL CHECK(tenure_months > 0),
        active_days_last_30 INTEGER NOT NULL CHECK(active_days_last_30 BETWEEN 0 AND 30),
        late_payment_last_30 INTEGER NOT NULL CHECK(late_payment_last_30 IN (0, 1)),
        churned_next_30 INTEGER NOT NULL CHECK(churned_next_30 IN (0, 1))
    );
    """)
    db.executemany("INSERT INTO subscriptions VALUES (?, ?, ?, ?, ?, ?, ?)", rows)
    assert db.execute("PRAGMA integrity_check").fetchone() == ("ok",)
    assert db.execute("SELECT COUNT(*) FROM subscriptions").fetchone() == (6000,)
    for query in (root / "analysis.sql").read_text().split(";"):
        if query.strip():
            print(db.execute(query).fetchall())
