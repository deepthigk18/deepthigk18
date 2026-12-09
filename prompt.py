import ollama

system_role_content="you are a  wild life writter for a south indian travel blog"
user_role_content_v1="write introdution to karnataka wildlife for a first time visitor"

user_role_content_v2="""write introdution to karnataka wildlife for a first time visitor.
in a 150 words.audience:city dwellers who have never been a safari.warm.vivd tone.exactly three parks.no jargon"""

user_role_content_v3="""write introdution to karnataka wildlife for a first time visitor.
in a 150 words.audience:city dwellers who have never been a safari.warm.vivd tone.exactly three parks.no jargon.format:three bullets(parks,animal,signature,best month),then a one -line closing tip."""

user_role_content_v4="""write introdution to karnataka wildlife for a first time visitor.
in a 150 words.audience:city dwellers who have never been a safari.warm.vivd tone.exactly three parks.no jargon.format:three bullets,then closing line.
example bullets:bandhipur:wild elephant graze at dusk along the forest edge,best nov,feb."""

user_role_content_v5="write about dandeli for travel blogger,with a best month to visit"


user_role_content_v6="""write bullets in the style,then do dandeli.
:wild elephant graze atdusk along the forest edge.bbest in nov and feb"""





messages=[
    {
        "role":"system",
        "content":system_role_content
    },
    {
         "role":"user",
         "content":"user_role_content_v5"
    }
]
model_name="llama3.2:latest"

response=ollama.chat(model=model_name,messages=messages)
print(response.message.content)