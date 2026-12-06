import extract

calls = {"n": 0}


def fake_call(text):
    calls["n"] += 1
    if calls["n"] == 1:
        return "not json at all"          # first attempt: garbage
    return '{"action_items": [{"owner": "Tom", "task": "x", "due": null}]}'


extract._call = fake_call                  # replace the network with this
result = extract.extract("anything")
print(result)
print("api calls made:", calls["n"])