from langchain_ollama import ChatOllama
from dotenv import load_dotenv


load_dotenv()

llm = ChatOllama(
    model = "mistral"
)
result = llm.invoke("write the 3 lines of lyrics on temple")

print(result.content)