from langchain_ollama import ChatOllama

model_name="llama3.2:latest"

llm=ChatOllama(model=model_name)

result=llm.invoke("what is artificial intelligence?")

print(result)
