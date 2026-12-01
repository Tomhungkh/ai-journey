import os # provide the os.environ, the dictionary of environment variables
import json # make a json file so that can be used in most language
from dotenv import load_dotenv # import command for using the data in environment
from openai import OpenAI # give command to connect to LLM
from dataclasses import dataclass, asdict # python inserted library
import sys
from pathlib import Path

if len(sys.argv) < 2:
    print('usage: uv run practice.py <file>')
    sys.exit(1)

path = sys.argv[1] # sys.argv[] get the object in the list i typed in powershell
text = Path(path).read_text(encoding="utf-8") # garbled text will appear if other is seeing my path

@dataclass # a short cut to write __init__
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
    {"role": "user", "content": text}
]

resp = client.chat.completions.create(  # connect to the model
    model=os.environ.get("LLM_MODEL"),
    messages=messages,
)
print(resp.choices[0].message.content) #print the first responded content of ai

data = json.loads(resp.choices[0].message.content) # transfer in to json form
result = TokenAnswer(topic=data["topic"], answer=data["answer"]) # transfer into dict
print(json.dumps(asdict(result), indent=2)) # print the dict with a better look