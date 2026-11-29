import ollama

messages=[{"role":"system","content":"you are experience assistant"}]
model_name="llama3.2:latest"

while True:
    user_prompt=input("you: ")
    if user_prompt=="bye":
         break
    user_role={"role":"user","content":user_prompt}
    
    messages.append(user_role)
    
    response=ollama.chat(model=model_name,messages=messages)
    response=response.message.content
    
    print("assistent :",response)
    assistent_role={"role":"assistent","content":response}