import chromadb

chroma_client = chromadb.Client()

collection = chroma_client.get_or_create_collection("my_collection")

documents =[{"id":"1","text":"This is the first document."},
            {"id":"2","text":"This is the second document."},]

collection.add(ids=[doc["id"] for doc in documents], documents=[doc["text"] for doc in documents])

#switch \'add'\ to \'upsert' to avoid adding the same document every time

query_text = "Hello, this is the first document."
query_result = collection.query(query_texts=[query_text], n_results=2)

print("Query Result:", query_result)