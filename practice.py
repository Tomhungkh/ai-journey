import os # 取用 os.environ：環境變數的 mapping
import json # JSON 文字 ↔ Python 物件：loads / dumps
from dotenv import load_dotenv  # 匯入函式：把 .env 的內容載入 os.environ
from openai import (
    APIConnectionError,
    AuthenticationError,
    BadRequestError,
    RateLimitError,
    OpenAI
) # 匯入 client 類別；真正連線是在建立 client 並呼叫時

import sys
from pathlib import Path
from dataclasses import dataclass, asdict

def fail(message: str, code: int = 1) -> None:  # message: str mean it is str, code: int=1 means its default integer is 1
                                                # -> None means it return nothing
    print(f"error: {message}", file=sys.stderr) # file=sys.stderr tell program 标准错误，放诊断信息
                                                # so that the wrong message won't be output to the result file if exist
    sys.exit(code)

if len(sys.argv) < 2:
    fail('usage: uv run practice.py <file>')

path = sys.argv[1] # 指令列參數清單的第 1 個（字串）；argv[0] 是腳本名稱
target = Path(path)

if not target.exists(): # check the error about file exist or not
    fail(f"no such file: {path}") 
if target.is_dir(): # 若是資料夾（不是檔案）就報錯
    fail(f"{path} is a directory, not a file")

try:
    text = target.read_text(encoding="utf-8")# turn a file on disk into a string in memory. 
                                              # 指定 utf-8；否則用系統預設編碼，非 ASCII 可能變亂碼
except PermissionError: # check the error about the permission
    fail(f"cannot read {path} (permission denied)")
except UnicodeDecodeError: # check the error about the file is utf-8 or not
    fail(f"{path} is not valid UTF-8 text")



@dataclass # 自動產生 __init__,__repr__,__eq__
class TokenAnswer:
    topic: str
    answer: str

load_dotenv() # 讀取 .env 檔案中的設定值，並載入到目前的環境變數
client = OpenAI( # 金鑰與位址都從環境變數讀取
    api_key=os.environ["LLM_API_KEY"],  # 必要值：缺少時直接 KeyError，立即失敗
    base_url=os.environ.get("LLM_BASE_URL") # 是指程式或工具向伺服器發送請求時所使用的起點地址，後面通常會接上具體的功能路徑
)

messages = [
    {"role": "system", "content": 'Be terse. Return only JSON: {"topic": "...", "answer": "..."}'},
    {"role": "user", "content": text}
]
try: # test the LLM model can be connected or not
    resp = client.chat.completions.create(  
        model=os.environ.get("LLM_MODEL"),
        messages=messages,
    ) # 送出請求並等待回覆（唯一的網路呼叫）
except AuthenticationError: # check the error about the correctness of the api key and account balance
    fail("auth failed -- check LLM_API_KEY and your account balance")
except BadRequestError as e: # as e just gives it a name. Add as e to the others only if you want their details in the message
    fail(f"bad request -- check LLM_MODEL ({e})")
except RateLimitError: # check the error about the limited rate
    fail("rate limited or out of quota -- retry in a minute")
except APIConnectionError: # check the error about the connection
    fail("cannot reach the API -- check network and LLM_BASE_URL")

raw = resp.choices[0].message.content  # 第一個候選回覆的原始文字（JSON 字串）

if not raw:
    fail("model returned an empty response")

try:
    data = json.loads(raw) # JSON 字串(string) → Python dict（解析，不是轉成 JSON）
except json.JSONDecodeError: # 檢查模型回覆是否為合法 JSON 文字
    fail(f"model did not return JSON -- got: {raw[:200]!r}") # 切片：前 200 個字元，避免整篇輸出洗版
                                                             # !r make everything included in "" so that \n and \t can also be seen
if not {"topic", "answer"} <= data.keys(): # {"topic", "answer"} — a set literal
                                           # data.keys(): json.loads 解析出來的 dict
                                           # A <= B 意思是「A 是 B 的子集」
    fail(f"unexpected keys: {list(data)}")

result = TokenAnswer(topic=data["topic"], answer=data["answer"]) # dict → 具名物件：從字典取值，建成 TokenAnswer 實例
print(json.dumps(asdict(result), indent=2))# dataclass → dict → 縮排後的 JSON 字串