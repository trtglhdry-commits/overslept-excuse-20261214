import os

LINE = (
    "My alarm went off at 6:00, I negotiated it down to 6:09 five "
    "times, and somehow signed for 11:40."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
