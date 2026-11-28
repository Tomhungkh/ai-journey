import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ["LLM_API_KEY"],
    base_url=os.environ.get("LLM_BASE_URL"),
)
MODEL = os.environ.get("LLM_MODEL", "deepseek-chat")

messages = [
    {"role": "system", "content": "You are a concise assistant. Answer in at most two sentences."}
]

print("Chat started. /exit to quit, /reset to clear history.\n")

turn = 0
while True:
    user_input = input("you: ").strip()

    if not user_input:
        continue
    if user_input == "/exit":
        break
    if user_input == "/reset":
        messages = messages[:1]          # keep only the system prompt
        turn = 0
        print("(history cleared)\n")
        continue

    messages.append({"role": "user", "content": user_input})

    resp = client.chat.completions.create(
        model=MODEL,
        messages=messages,               # the whole conversation, every time
        timeout=30,
    )

    reply = resp.choices[0].message.content
    messages.append({"role": "assistant", "content": reply})
    turn += 1

    print(f"ai: {reply}")
    print(
        f"    [turn {turn} | messages={len(messages)} "
        f"| prompt={resp.usage.prompt_tokens} | completion={resp.usage.completion_tokens}]\n"
    )