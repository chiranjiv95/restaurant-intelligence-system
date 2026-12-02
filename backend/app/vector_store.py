import chromadb

client = chromadb.PersistentClient(
    path="./chroma_db"
)

restaurant_collection = client.get_or_create_collection(
    name="restaurants"
)

