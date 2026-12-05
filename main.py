import os

from dotenv import load_dotenv
from importlib.metadata import version
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_nvidia_ai_endpoints import ChatNVIDIA


found = load_dotenv()
if found:
    print("env file loaded")

GOOGLE_MODEL = os.getenv("GOOGLE_MODEL")
NVIDIA_MODEL = os.getenv("NVIDIA_MODEL")

core_version = version("langchain-core")
print(core_version)
lg_version = version("langgraph")
print(lg_version)

def main():

    llm_genai = ChatGoogleGenerativeAI(model = GOOGLE_MODEL , temperature = 0)
    response = llm_genai.invoke("write a poem in one sentence not more than 10 words")
    print(f'Response form gimini :{response}')
    
    llm_nvidia = ChatNVIDIA(model = NVIDIA_MODEL,temperature = 0)
    response = llm_nvidia.invoke("write a poem in one sentence not more than 10 words")
    print(f'Response form nvidia :{response}')

    print("setup complete")

if __name__ == "__main__" :
    main()


