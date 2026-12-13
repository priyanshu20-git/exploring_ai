import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key kaha hai bhai")

client=Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"
role="user"
prompt="Suggest a name for clothing brand"

# System (describing syatem role)

message_system={
        "role":"system",
        "content":"You are a brand manager who suggests name for the company.Name should be only of one word.Suggest only one name"
}

message={
    "role": role,
    "content": prompt
}

# fist we need to give it the role before asking the question so the system message is passed first
messages=[message_system,message]

#Temperature is by default 0 and the range of temp is [0,2]

response=client.chat.completions.create(model=model,messages=messages,temperature=2)

print("#######################################")

answer=response.choices[0].message.content
print(answer)