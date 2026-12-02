from .embeddings import generate_embedding
from .vector_store import restaurant_collection


def search_restaurants(query: str, n_results: int = 5):
    query_embedding = generate_embedding(query)

    results = restaurant_collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results
    )

    restaurants = []

    for i in range(len(results["ids"][0])):
        restaurant = {
            "id": int(results["ids"][0][i]),
            "name": results["metadatas"][0][i]["name"],
            "city": results["metadatas"][0][i]["city"],
            "cuisine": results["metadatas"][0][i]["cuisine"].split(", "),
            "rating": results["metadatas"][0][i]["rating"],
            "distance": results["distances"][0][i]
        }

        restaurants.append(restaurant)

    return restaurants