def evaluate(name, cases, run, check):
    right = 0
    for case in cases:
        try:
            got = run(case)
        except Exception as e:
            print(f"ERR {type(e).__name__}: {e}")
            continue
        ok = check(got, case)
        right += ok
        print(f"{'OK' if ok else 'XX'} {str(case)[:40]:42} -> {got!r}")
    print(f"\n{name}: {right}/{len(cases)}")