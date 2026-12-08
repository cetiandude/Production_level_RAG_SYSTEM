import os
import gc
from langchain_nvidia_ai_endpoints import NVIDIAEmbeddings
from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
import tempfile
from langchain_chroma import Chroma
from pathlib import Path

Base_dir = Path(__file__).resolve().parent.parent/".env"

load_dotenv(Base_dir)
api_key = os.getenv("NVIDIA_API_KEY")
model_name = os.getenv("NVIDIA_EMBEDDING_MODEL")



embedding_model = NVIDIAEmbeddings(
    model=model_name,
    api_key=api_key,
    truncate="END",
    )
# Sample documents
SAMPLE_DOCS = [
    Document(
        page_content="LangChain is a framework for developing applications powered by language models.",
        metadata={"source": "langchain_docs", "topic": "overview"},
    ),
    Document(
        page_content="LangGraph is a library for building stateful, multi-actor applications with LLMs.",
        metadata={"source": "langgraph_docs", "topic": "overview"},
    ),
    Document(
        page_content="Vector stores are databases optimized for storing and searching embeddings.",
        metadata={"source": "vector_guide", "topic": "database"},
    ),
    Document(
        page_content="RAG combines retrieval with generation for more accurate LLM responses.",
        metadata={"source": "rag_guide", "topic": "architecture"},
    ),
    Document(
        page_content="Embeddings convert text into numerical vectors for semantic similarity.",
        metadata={"source": "embeddings_guide", "topic": "fundamentals"},
    ),
    Document(
        page_content="Chroma is an open-source embedding database for AI applications.",
        metadata={"source": "chroma_docs", "topic": "database"},
    ),
    Document(
        page_content="FAISS is a library for efficient similarity search developed by Facebook.",
        metadata={"source": "faiss_docs", "topic": "database"},
    ),
    Document(
        page_content="Pinecone is a managed vector database service for production workloads.",
        metadata={"source": "pinecone_docs", "topic": "database"},
    ),
]

def chroma_basic():
    with tempfile.TemporaryDirectory() as tempdir:
        vector_store = Chroma.from_documents(
            documents= SAMPLE_DOCS,
            embedding = embedding_model,
            collection_name = "vector_sample",
            persist_directory = tempdir
            )
        print(f"Vector store created {vector_store._collection.count()} documents and persisted ") # checking total docs in the vector store

        # perform similarity search
        query = "what is langchain ?"
        result = vector_store.similarity_search(query=query,k=1)
        #print(f"similarity search of top 1 is {result}and similarity_search output type{type(result)}")
        
        for i,doc in enumerate(result):
            print(f"Result{i+1}:{doc.page_content} (source :{doc.metadata['source']})")

        
        vector_store._client._system.stop()
        del vector_store
        gc.collect()

def similarity_search_with_score():
    with tempfile.TemporaryDirectory() as tempdir:
        vector_store = Chroma.from_documents(
            documents=SAMPLE_DOCS,
            embedding=embedding_model,
            persist_directory = tempdir,
            )

        query = "Explain Vector stores"
        result = vector_store.similarity_search_with_score(query=query,k=3)
        print(f"Top 3 results with score for query '{query}'")

        for i,(doc,score) in enumerate(result):
            final_score = 1 / (1+score)
            print(f"Result {i+1} : {doc.page_content}(score:{final_score:.4f},Source :{doc.metadata['source']})")
        vector_store._client._system.stop()
        del vector_store
        gc.collect

def metadata_filtering():
    with tempfile.TemporaryDirectory() as tempdir:
        vector_store = Chroma.from_documents(
            documents=SAMPLE_DOCS,
            embedding=embedding_model,
            persist_directory=tempdir
        )

        query = "what databases are available"
        filter_criteria = {"topic":"database"}
        filter_result = vector_store.similarity_search(query,k=5,filter=filter_criteria)

        print(f"Result with meta data filtering for query'{query}'")
        for i,doc in enumerate(filter_result):
            print(f"Result{i+1}: {doc.page_content}(source :{doc.metadata['source']})")

        vector_store._client._system.stop()
        del vector_store
        gc.collect()





if __name__ == "__main__":
    #chroma_basic()
    #similarity_search_with_score()
    metadata_filtering()

