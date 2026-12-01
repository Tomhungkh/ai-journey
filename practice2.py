import os
import json
from openai import OpenAI
from dotenv import load_dotenv
from dataclasses import dataclass

@dataclass
class identity:
    topic: str
    answer: str

load_dotenv()
client= OpenAI(
    api_key= os.environ["LLM_API_KEY"],
    base_url= os.environ.get("LLM_BASE_URL")
)
messages= [{"role":"system", "content":'be concise and precise. reply only JSON: {"topic": "...", "answer": "..."}'},
           {"role":"user", "content":'who are you? where are you from? Where should you go' }
           ]

resp = client.chat.completions.create(
    model= os.environ.get("LLM_MODEL"),
    messages=messages
)

text = resp.choices[0].message.content
data = json.loads(text)
obj = identity(topic=data["topic"], answer=data["answer"])
print(obj)