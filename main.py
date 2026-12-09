import os

LINE = "fix(checkout): guard null cart behind 500s on every order since 16:41 deploy; pushed 16:58"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
