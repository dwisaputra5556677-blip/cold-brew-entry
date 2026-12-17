import os
ENTRY = "100g coarse coffee + 500g cold water (1:5) in jar; stir, cover, steep 16h room temp; strain through cloth, chill. Dilute 1:1 over ice."
def validate(entry):
    assert 1 <= len(entry) <= 180, "gate 1-180 chars"
    assert entry.strip(), "not blank"

validate(ENTRY)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)
