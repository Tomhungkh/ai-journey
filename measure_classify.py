from classify import classify
from classify_inputs import CASES

right = 0
for text, truth in CASES:
    try:
        got = classify(text)
    except Exception as e:
        print(f"ERR  truth={truth:8} {type(e).__name__}: {e}")
        continue
    ok = got.label == truth
    right += ok
    print(f"{'OK ' if ok else 'XX '} truth={truth:8} got={got.label:8} conf={got.confidence:.2f}  {text[:38]}")

print(f"\n{right}/{len(CASES)} correct")
