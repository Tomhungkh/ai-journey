import time
from memory import summarize
from extract import client, MODEL

SYSTEM = "You are terse. Answer in at most 3 sentences."


def stream_reply(messages) -> tuple[str, float, object]:
    t0 = time.perf_counter()
    stream = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        stream=True,
        temperature=0.7,
        stream_options={"include_usage": True}
    )
    parts, first_at, usage = [], None, None
    for chunk in stream:
        if chunk.usage:
            usage = chunk.usage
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
    return "".join(parts), first_at or 0.0, usage


def trim(messages, keep_turns=5):
    convo = messages[1:]
    start = max(0, len(convo) - keep_turns * 2)
    if start % 2 == 1:        # would start on an assistant reply
        start += 1
    return messages[:1] + convo[start:]

state = {"summary": "", "summarized": 0}
def window_of(messages, keep_turns=5):
    convo = messages[1:]
    start = max(0, len(convo) - keep_turns * 2)
    if start % 2 == 1:
        start += 1

    if start > state["summarized"]:
        new = convo[state["summarized"]:start]
        state["summary"] = summarize(state["summary"], new)
        state["summarized"] = start
        print(f"[summary updated: {len(state['summary'].split())} words, {start} msgs folded]")
    
    system = SYSTEM
    if state["summary"]:
        system += "\n\nSummary of earlier conversation:\n" + state["summary"]
    return [{"role": "system", "content": system}] + convo[start:]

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
            state["summary"] = ""
            state["summarized"] = 0
            print("(history cleared)")
            continue

        messages.append({"role": "user", "content": user})

        window = window_of(messages)
        print(f"ai: ", end="", flush=True)
        reply, ttft, usage = stream_reply(window)
        messages.append({"role": "assistant", "content": reply})

        toks = f"in={usage.prompt_tokens} out={usage.completion_tokens}" if usage else "usage=unavailable"
        print(f"[turns={len(messages)//2} sent={len(window)} {toks} ttft={ttft:.2f}s]")

if __name__ == "__main__":
    main()