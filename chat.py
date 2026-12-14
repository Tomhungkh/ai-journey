import time

from extract import client, MODEL

SYSTEM = "You are terse. Answer in at most 3 sentences."


def stream_reply(messages) -> tuple[str, float]:
    t0 = time.perf_counter()
    stream = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        stream=True,
        temperature=0.7,
    )
    parts, first_at = [], None
    for chunk in stream:
        if not chunk.choices:
            continue
        delta = chunk.choices[0].delta.content
        if not delta:
            continue
        if first_at is None:
            first_at = time.perf_counter() - t0
        parts.append(delta)
        print(delta, end="", flush=True)
    print()
    return "".join(parts), first_at or 0.0


def trim(messages, keep_turns=5):
    convo = messages[1:]
    start = max(0, len(convo) - keep_turns * 2)
    if start % 2 == 1:        # would start on an assistant reply
        start += 1
    return messages[:1] + convo[start:]


def main():
    messages = [{"role": "system", "content": SYSTEM}]
    while True:
        user = input("\nyou: ").strip()
        if not user:
            continue
        if user in {"/exit", "/quit"}:
            break
        if user == "/reset":
            messages = messages[:1]
            print("(history cleared)")
            continue

        messages.append({"role": "user", "content": user})

        window = trim(messages)
        print(f"ai: ", end="", flush=True)
        reply, ttft = stream_reply(window)
        messages.append({"role": "assistant", "content": reply})

        print(f"[turns={len(messages)//2} sent={len(window)} chars={len(reply)} ttft={ttft:.2f}s]")


if __name__ == "__main__":
    main()