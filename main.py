import os

LINE = "I lit the crime scene: you, eating Dad's last pork chop cold, mumbling 'he'd want me strong.' At breakfast you'll blame your brother \u2014 he moved out in June."

assert 1 <= len(LINE) <= 160
assert LINE.strip() == LINE
assert "\n" not in LINE

try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
except OSError:
    pass

print(LINE)
