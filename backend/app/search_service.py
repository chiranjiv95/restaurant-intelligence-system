import ollama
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


def ask_restaurant_question(question: str):
    query_embedding = generate_embedding(question)

    results = restaurant_collection.query(
        query_embeddings=[query_embedding],
        n_results=5
    )

    documents = results["documents"][0]
    metadata = results["metadatas"][0]
    ids = results["ids"][0]

    sources = []

    for i in range(len(ids)):
        source = {
            "id": int(ids[i]),
            "name": metadata[i]["name"]
        }

        sources.append(source)

    if not documents:
        return {
            "answer": "I couldn't find relevant restaurant information to answer your question.",
            "sources": []
        }

    context = "\n".join(documents)

    prompt = f"""
    You are a helpful restaurant recommendation assistant.

    Answer the user's question using only the restaurant information provided below.
    If the information is insufficient, say so. Do not invent facts.

    Restaurant information:
    {context}

    User question:
    {question}
    """

    response = ollama.chat(
        model="gemma3:4b",
        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ]
    )

    return {
        "answer": response["message"]["content"],
        "sources": sources
    }


if __name__ == "__main__":
    result = ask_restaurant_question(
        "Recommend Indian restaurants in Cuttack"
    )

    print("Answer:", result["answer"])
    print("Sources:", result["sources"])