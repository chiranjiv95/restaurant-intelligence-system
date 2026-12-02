from sqlalchemy.orm import Session
from .models import OutboxEvent
from .embeddings import generate_embedding
from .vector_store import restaurant_collection
from .document_builder import build_restaurant_document


def get_pending_events(db: Session):
    return (
        db.query(OutboxEvent)
        .filter(OutboxEvent.status == "pending")
        .order_by(OutboxEvent.created_at)
        .all()
    )

def process_event(event: OutboxEvent):
    payload = event.payload

    document = build_restaurant_document(payload)
    embedding = generate_embedding(document)

    restaurant_collection.upsert(
        ids=[str(payload["id"])],
        documents=[document],
        embeddings=[embedding],
        metadatas=[{
            "name": payload["name"],
            "city": payload["city"],
            "cuisine": ", ".join(payload["cuisine"]),
            "rating": payload["rating"]
        }]
    )

def process_pending_events(db: Session):
    events = get_pending_events(db)

    for event in events:
        event_id = event.id

        try:
            process_event(event)

            event.status = "processed"
            event.attempts += 1
            event.last_error = None

            db.commit()

        except Exception as error:
            db.rollback()

            event = db.get(OutboxEvent, event_id)
            event.attempts += 1
            event.last_error = str(error)

            db.commit()