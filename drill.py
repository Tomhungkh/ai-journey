def extract(text: str, attempts: int = 2) -> TokenAnswer:
    last_error = None
    for _ in range(attempts):
        reply = _call(text)
        try:
            data = json.loads(reply)
        except json.JSONDecodeError as e:
            last_error = e
            continue

        if not isinstance(data, dict) or not {"action_items"} <= data.keys():
            last_error = ValueError(f"unexpected shape: {reply[:120]!r}")
            continue

        items = data["action_items"]
        if not items:
            raise ValueError("no action items found")

        first = items[0]
        return TokenAnswer(topic="action item", answer=first.get("task", ""))

    raise RuntimeError(f"extraction failed after {attempts} attempts: {last_error}")