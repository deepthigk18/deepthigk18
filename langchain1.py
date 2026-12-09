from langchain_ollama import ChatOllama

model_name="llama3.2:latest"

llm=ChatOllama(model=model_name)

response=llm.invoke("what is artificial intelligence?")

print(response)
