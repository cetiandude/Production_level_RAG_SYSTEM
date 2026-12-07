import os 
from dotenv import load_dotenv 
load_dotenv()
from pathlib import Path
from langchain_community.document_loaders import (TextLoader,PyPDFLoader,DirectoryLoader,WebBaseLoader)
import tempfile

Base_path = Path(__file__).parent.parent
path_pdf = Base_path/"data"/"langchain_demo.pdf"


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


def load_pdf_file(path_pdf):
    try:
        loader = PyPDFLoader(path_pdf)
        documents = loader.load()

        for i,doc in enumerate(documents):
            try:
                print(f"Document {i}")
            except Exception as e:
                print(f"Error occurred while printing document {i}: {e}")
            print(f"Metadata for Document {i}: {doc.metadata}")
            print(f"Content for Document {i}: {doc.page_content[:100]}")
    except Exception as e:
        print(f"Error occurred while loading PDF file: {e}")

def load_web_page():
    URL ="https://example.com"
    loader = WebBaseLoader(URL,bs_kwargs={"parse_only":None})
    documents = loader.load()



if __name__ == "__main__":
    # load_text_file()
    load_pdf_file(path_pdf)
    # load_web_page()
