"""Removing an account takes its reading sessions along, and nobody else's."""

from datetime import datetime

from sqlalchemy import delete, func, select

from app import users
from app.db import SessionLocal
from conftest import Installed

store = Installed("store")
GONE, KEPT = 4711, 4712


def test_a_removed_accounts_sessions_go(client):
    now = datetime(2026, 1, 1)
    with SessionLocal() as db:
        store.ensure_table(db)
        for uid in (GONE, KEPT):
            row = {"user_id": uid, "book_id": 1, "series_id": 1, "started_at": now, "ended_at": now, "seconds": 5}
            db.execute(store.table.insert().values(**row))
        db.commit()
        users.forget(db, GONE)
        db.commit()
        user = store.table.c.user_id
        left = dict(db.execute(select(user, func.count()).where(user.in_([GONE, KEPT])).group_by(user)).tuples().all())
        assert left == {KEPT: 1}
        db.execute(delete(store.table).where(user == KEPT))
        db.commit()
