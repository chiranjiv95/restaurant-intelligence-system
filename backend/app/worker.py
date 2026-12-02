import time

from .database import SessionLocal
from .outbox_service import process_pending_events


def run_worker():
    print("Outbox worker started...")

    while True:
        db = SessionLocal()

        try:
            process_pending_events(db)
        except Exception as error:
            print(f"Worker error: {error}")
        finally:
            db.close()

        time.sleep(5)


if __name__ == "__main__":
    run_worker()