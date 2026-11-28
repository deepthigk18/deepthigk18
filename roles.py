import ollama

messages=[
    {
        "role":"system",
        "content":"you are bengaluru funny auto driver,reply with one line in english"
    },
    {
        "role":"user",
        "content":"what is ai?"
    }
]

model_name="llama3.2:latest"

response=ollama.chat(model=model_name,messages=messages)
print(response.message.content)
