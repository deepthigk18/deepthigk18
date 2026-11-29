import ollama

models="llama3.2:latest"
prompt="what is machine learning in one sentence"
response=ollama.generate(model=models,prompt=prompt)

print(response.response)