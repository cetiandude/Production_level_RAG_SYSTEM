import os 
from dotenv import load_dotenv 
load_dotenv()
from pathlib import Path
from langchain_community.document_loaders import TextLoader
import tempfile

def load_text_file():
    with tempfile.NamedTemporaryFile(delete=False,suffix =".txt") as temp_file:
        temp_file.write(b"Hello, this is a sample text file \n just for testing Textloader")
        temp_file_path = temp_file.name

    try:
        loader = TextLoader(temp_file_path, encoding="utf-8")
        documents = loader.load()

        print(f"Loaded {len(documents)} documents from the text file.")
        print(documents[0].page_content[:100])
            
        # for doc in documents:
        #     print(doc.metadata)
        #     print(doc.page_content)
    except Exception as e:
        print(f"Error occurred while loading text file: {e}")
    finally:
        os.remove(temp_file_path) 

if __name__ == "__main__":
    load_text_file()
