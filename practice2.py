import os
import json
import sys
from dotenv import load_dotenv
from dataclasses import dataclass, asdict
from pathlib import Path
from openai import(
    OpenAI,
    RateLimitError,
    BadRequestError,
    APIConnectionError,
    AuthenticationError
)

def fail(message: str, code: int=1) -> None:
    print(f"error: {message}",file=sys.stderr)
    sys.exit(code)

if len(sys.argv) < 2:
    fail("usage: uv run practice2.py <file>")

path= sys.argv[1]
target= Path(path)

if not target.exists():
    fail(f"file does not exist {path}")
if target.is_dir():
    fail(f"{path} is a directory")

try:
    text= target.read_text(encoding="utf-8")
except PermissionError:
    fail("permission denied")
except UnicodeDecodeError:
    fail("file is not a valid UTF-8 text")

@dataclass
class identity:
    topic: str
    answer: str

load_dotenv()
client= OpenAI(
    api_key=os.environ["LLM_API_KEY"],
    base_url=os.environ.get("LLM_BASE_URL")
    )

messages = [
    {"role": "system", "content": 'Be terse. Return only JSON: {"topic": "...", "answer": "..."}'},
    {"role": "user", "content": text}
]

try:
    resp= client.chat.completions.create(
        model=os.environ.get("LLM_MODEL"),
        messages=messages,
    )
except APIConnectionError:
    fail("cannot reach the API -- check network and LLM_BASE_URL")
except RateLimitError:
    fail("rate limited or out of quota -- retry in a minute")
except AuthenticationError:
    fail("auth failed -- check LLM_API_KEY and your account balance")
except BadRequestError as e:
    fail(f"bad request -- check LLM_MODEL ({e})")

raw= resp.choices[0].message.content

if not raw:
    fail("model reply empty response")

try:
    data= json.loads(raw)
except json.JSONDecodeError:
    fail(f"model did not return JSON -- got: {raw[:200]!r}")

if not {"topic", "answer"} <= data.keys():
    fail(f"unexpected keys: {list(data)}")

result= identity(topic=data["topic"], answer=data["answer"])
print(json.dumps(asdict(result), indent=2))