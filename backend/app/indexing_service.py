from .document_builder import build_restaurant_document
from .embeddings import generate_embedding
from .vector_store import restaurant_collection


def index_restaurant(restaurant):
    payload = {
        "id": restaurant.id,
        "name": restaurant.name,
        "city": restaurant.city,
        "cuisine": restaurant.cuisine,
        "rating": float(restaurant.rating) if restaurant.rating is not None else None
    }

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