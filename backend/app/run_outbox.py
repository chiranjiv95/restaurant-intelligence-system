from .database import SessionLocal
from .outbox_service import process_pending_events


def main():
    db = SessionLocal()

    try:
        process_pending_events(db)
    finally:
        db.close()


if __name__ == "__main__":
    main()