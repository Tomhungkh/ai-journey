import classify as c


def fake(reply):
    return lambda text, system=None, tries=3: reply


replies = [
    "not json",
    '{"label":"bug"}',
    '{"label":"bug","confidence":null}',
    '{"label":["bug"],"confidence":0.9}',
    '{"label":"other","confidence":"0.4"}',
]

for r in replies:
    c._call = fake(r)
    try:
        print("OK   ", c.classify("x"))
    except Exception as e:
        print("RAISE", type(e).__name__, "|", str(e)[:80])
