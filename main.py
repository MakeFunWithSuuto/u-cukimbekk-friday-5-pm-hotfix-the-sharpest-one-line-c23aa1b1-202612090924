import os

LINE = "fix(checkout): guard null cart that 500'd every order since 16:41 deploy; tests Monday"

assert 1 <= len(LINE) <= 100

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
