import os
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from openai import AuthenticationError

MODEL = os.environ.get("LLM_MODEL", "deepseek-chat")

load_dotenv()
llm = ChatOpenAI(
    model=MODEL,
    api_key=os.environ["LLM_API_KEY"],
    base_url=os.environ.get("LLM_BASE_URL"),
    temperature=0,
    max_retries=2,
    timeout=30
)

QUESTION = "What is a token? Answer in one sentence."

print("---invoke---")
try:
    resp = llm.invoke(QUESTION)
except AuthenticationError:
    print("auth failed")
print(resp.content)            # the text only
print(resp.usage_metadata)     # {'input_tokens': ..., 'output_tokens': ..., 'total_tokens': ...}
print(resp.response_metadata)  # {'finish_reason': 'stop', 'token_usage': {...}, 'model_name': ...}

print("\n---stream---")
for chunk in llm.stream(QUESTION):
    print(chunk.content, end="", flush=True)
print()