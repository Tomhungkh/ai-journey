import os # provide the os.environ, the dictionary of environment variables
import json
from dotenv import load_dotenv
from openai import OpenAI
from dataclasses import dataclass

@dataclass
class TokenAnswer:
    topic: str
    answer: str

load_dotenv() # 讀取 .env 檔案中的設定值，並載入到目前的環境變數
client = OpenAI( # 手動傳入金鑰或自訂網址
    api_key=os.environ["LLM_API_KEY"],
    base_url=os.environ.get("LLM_BASE_URL") # 是指程式或工具向伺服器發送請求時所使用的起點地址，後面通常會接上具體的功能路徑
)
print(type(client))
print(client.base_url)

messages = [
    {"role": "system", "content": 'Be terse. Return only JSON: {"topic": "...", "answer": "..."}'},
    {"role": "user", "content": "What is a token?"}
]
print(messages)
print(len(messages))
print(messages[1]["content"])

resp = client.chat.completions.create(
    model=os.environ.get("LLM_MODEL"),
    messages=messages,
)
print(resp.choices[0].message.content)

data = json.loads(resp.choices[0].message.content)
print(type(data))
print(data)

result = TokenAnswer(topic=data["topic"], answer=data["answer"])
print(result)