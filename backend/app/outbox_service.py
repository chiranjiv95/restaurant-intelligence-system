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
        .with_for_update(skip_locked=True)
        .first()
    )

def process_event(event: OutboxEvent):
    payload = event.payload

    if event.event_type == "restaurant.upsert":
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

    elif event.event_type == "restaurant.delete":
        restaurant_collection.delete(
            ids=[str(payload["id"])]
        )

    else:
        raise ValueError(f"Unsupported event type: {event.event_type}")

def process_pending_events(db: Session):
    event = get_pending_events(db)

    if event is None:
        return

    try:
        process_event(event)

    except Exception as error:
        event.attempts += 1
        event.last_error = str(error)

    else:
        event.status = "processed"
        event.attempts += 1
        event.last_error = None

    db.commit()