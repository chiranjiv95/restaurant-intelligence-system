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

    if not documents:
        return "I couldn't find relevant restaurant information to answer your question."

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

    return response["message"]["content"]


if __name__ == "__main__":
    answer = ask_restaurant_question(
        "Which restaurant in Cuttack offers free home delivery?"
    )
    print(answer)