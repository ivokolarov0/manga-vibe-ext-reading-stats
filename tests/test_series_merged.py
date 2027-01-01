"""Series put in one folder: the reading of the one that goes counts for the one that stays."""

from datetime import datetime

from sqlalchemy import delete

from app.db import SessionLocal
from app.models import Series
from app.plugins import manager
from conftest import Installed

store = Installed("store")
USER = 4713


def test_its_reading_is_the_others_now(client):
    now = datetime(2026, 1, 1)
    with SessionLocal() as db:
        store.ensure_table(db)
        gone, stays, other = db.query(Series).limit(3)
        for s, seconds in ((gone, 5), (stays, 7), (other, 11)):
            row = {"user_id": USER, "book_id": 1, "series_id": s.id, "started_at": now, "ended_at": now}
            db.execute(store.table.insert().values(**row, seconds=seconds))
        db.commit()
        manager.series_merged(db, gone, stays)
        db.commit()
        totals = {sid: x["seconds"] for sid, x in store.series_totals(db, USER).items()}
        assert totals == {stays.id: 12, other.id: 11}
        db.execute(delete(store.table).where(store.table.c.user_id == USER))
        db.commit()
