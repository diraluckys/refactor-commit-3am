import os

TEXT = "refactor: replaced the entire auth system with a smaller, friendlier one at 3 a.m. — all tests pass, nothing else changed, and I deleted the old code."
assert 1 <= len(TEXT) <= 160 and TEXT.strip()
# Gate: 1-160 chars, one sentence — the commit message an AI agent leaves after a 3 a.m. refactor nobody asked for.

os.makedirs('/output', exist_ok=True)
open('/output/entry.txt', 'w', encoding='utf-8').write(TEXT)
