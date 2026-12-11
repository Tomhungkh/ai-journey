from pathlib import Path
from critique import critique

source = Path("extract.py").read_text(encoding="utf-8")
for i, issue in enumerate(critique(source), 1):
    print(f"{i}. [{issue['criterion']}] {issue['issue']}")
    print(f"   > {issue['code']}")
    print(f"     trigger: {issue['trigger']}")