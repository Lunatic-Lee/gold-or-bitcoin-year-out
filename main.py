import os

ENTRY = "Bitcoin. In 5,000 years gold never settled a payment at 3 a.m. from an airport phone. Code moves; rocks don't."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
