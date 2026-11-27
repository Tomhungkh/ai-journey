import os
import time

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ["LLM_API_KEY"],
    base_url=os.environ.get("LLM_BASE_URL"),
)

t0 = time.perf_counter()
resp = client.chat.completions.create(
    model=os.environ.get("LLM_MODEL", "deepseek-chat"),
    messages=[
        {"role": "system", "content": "You are terse."},
        {"role": "user", "content": "In one sentence, what is a token?"},
    ],
    timeout=30,
)
elapsed = time.perf_counter() - t0

print(resp.choices[0].message.content)

u = resp.usage
print(f"\nmodel:   {resp.model}")
print(f"tokens:  in={u.prompt_tokens} out={u.completion_tokens} total={u.total_tokens}")
print(f"latency: {elapsed:.2f}s")