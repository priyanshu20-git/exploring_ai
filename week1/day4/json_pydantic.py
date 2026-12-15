import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key is not there")

client=Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"
role="user"

# We need to structure the outut from llm therefore we will treat each of them as ticket that will be bascially a class containing our required output in json format

from pydantic import BaseModel
class Ticket(BaseModel):
    name:str
    email:str
    issue:str

schema=Ticket.model_json_schema()

response_format={
    "type":"json_object"
}

system_prompt=f""""
Extract the personal information from the ticket strictly based on this schema and give a json output.
{schema}
"""

message_system={
    "role": "system",
    "content": system_prompt
}

# the text variable will be the email written by the customers and we need to extract the name,email and type of issue from the email

text="Hello my name is Priyanshu.I am from Katihar,Bihar.I brought an Iphone from your store.I am very happy. This Iphone cots 1.5lakhs.My email is abcd@gmail.com and my mobile number is 9877373949. But unfortunately my Iphone is not working since last few days."

# we are describing prompt in the prompt variable that will be passed to the llm as request
prompt=f"""
This is a customer ticket.Please extract the personal information from this.
{text}
"""

message={
    "role":role,
    "content":prompt
}

messages=[message_system,message]

response=client.chat.completions.create(model=model,messages=messages,response_format=response_format)

answer=response.choices[0].message.content
print(answer)


# Now since the output is in json format ans now we want to read it so we can do it by

import json
raw_json=answer
data_file=json.loads(raw_json)
ticket=Ticket(**data_file)

print(ticket.name)
print(ticket.email)
print(ticket.issue)