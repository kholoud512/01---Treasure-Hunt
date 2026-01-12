import re

print("Reading file...")

with open("step_17.txt", "r", encoding="utf-8", errors="ignore") as f:
    text = f.read()

# regex for lowercase sha256
pattern = r"[a-f0-9]{64}"

matches = re.findall(pattern, text)

unique_hashes = list(set(matches))

print(f"\nFound {len(unique_hashes)} possible hash(es):\n")

for i, h in enumerate(unique_hashes, 1):
    print(f"{i}. {h}")
