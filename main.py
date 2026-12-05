import os

ENTRY = "Bitcoin. In 5,000 years gold never settled a payment at 3 a.m. from an airport phone. Code moves; rocks don't."

assert 1 <= len(ENTRY) <= 140 and "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must be a single line of 1-140 characters"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
