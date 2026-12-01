import os # 取用 os.environ：環境變數的 mapping
import json # 匯入「把 .env 讀進環境變數」的函式
from dotenv import load_dotenv # import command for using the data in environment
from openai import OpenAI # 匯入 client 類別；真正連線是在建立 client 並呼叫時
from dataclasses import dataclass, asdict # Python 標準庫（內建）
import sys
from pathlib import Path

if len(sys.argv) < 2:
    print('usage: uv run practice.py <file>')
    sys.exit(1)

path = sys.argv[1] # 指令列參數清單的第 1 個（字串）；argv[0] 是腳本名稱
text = Path(path).read_text(encoding="utf-8") # 指定 utf-8；否則用系統預設編碼，非 ASCII 可能變亂碼

@dataclass # 自動產生 __init__,__repr__,__eq__
class TokenAnswer:
    topic: str
    answer: str

load_dotenv() # 讀取 .env 檔案中的設定值，並載入到目前的環境變數
client = OpenAI( # 金鑰與位址都從環境變數讀取
    api_key=os.environ["LLM_API_KEY"],  # 必要值：缺少時直接 KeyError，立即失敗
    base_url=os.environ.get("LLM_BASE_URL") # 是指程式或工具向伺服器發送請求時所使用的起點地址，後面通常會接上具體的功能路徑
)
print(type(client))
print(client.base_url)

messages = [
    {"role": "system", "content": 'Be terse. Return only JSON: {"topic": "...", "answer": "..."}'},
    {"role": "user", "content": text}
]

resp = client.chat.completions.create(  
    model= os.environ.get("LLM_MODEL"),
    messages=messages,
) # 送出請求並等待回覆（唯一的網路呼叫）
print(resp.choices[0].message.content)  # 印出第一個候選回覆的原始文字（JSON 字串）
data = json.loads(resp.choices[0].message.content) # JSON 字串 → Python dict（解析，不是轉成 JSON）
result = TokenAnswer(topic=data["topic"], answer=data["answer"]) # dict → 具名物件：從字典取值，建成 TokenAnswer 實例
print(json.dumps(asdict(result), indent=2))# dataclass → dict → 縮排後的 JSON 字串