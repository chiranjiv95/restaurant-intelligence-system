import ollama

document = (
    "Jasmine is a restaurant in Cuttack. "
    "It serves Indian cuisine. "
    "Its customer rating is 5 out of 5."
)

def generate_embedding(document: str) -> list[float]:
    response = ollama.embed(
        model="nomic-embed-text",
        input=document
    )

    return response["embeddings"][0]

if __name__ == "__main__":
    embedding = generate_embedding(document)

    print("Embedding dimensions:", len(embedding))
    print("First 5 values:", embedding[:5])

