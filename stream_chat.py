import time

from extract import client, MODEL

SYSTEM = "Answer in 3 short sentences."

def ask_stream(question: str) -> str:
    t0 = time.perf_counter() 
    stream = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content":SYSTEM},
            {"role": "user", "content": question}
        ],
        stream=True,
        temperature=0
    )

    first_at = None
    parts = []

    for chunk in stream:
        if not chunk.choices: # give return one by one by time (due to stream=True)
            continue
        delta = chunk.choices[0].delta.content # choices 回答「有几个答案」；delta 回答「what is change in this reply」
        if not delta:
            continue
        if first_at is None:
            first_at = time.perf_counter() - t0
        parts.append(delta)
        print(delta, end="", flush=True) # lush=True tells print() to write the text out immediately instead of leaving it in Python's output buffer.

    total = time.perf_counter() - t0
    print(f"\n\nTTFT {first_at:.2f}s | total {total:.2f}s")
    return "".join(parts)

def ask_blocking(question: str) -> str:
    t0 = time.perf_counter()
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "system", "content": SYSTEM},
                  {"role": "user", "content": question}],
        temperature=0,
    )
    text = resp.choices[0].message.content
    print(f"blocking total {time.perf_counter()-t0:.2f}s")
    return text

if __name__ == "__main__":
    for i in range(3):
        print(f"--- run {i+1} streaming")
        ask_stream("What is a token")
        print(f"--- run {i+1} blocking")
        ask_blocking("What is a token")