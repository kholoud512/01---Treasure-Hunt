# Step 17

## What I did
1. Opened the URL from Step 16 in the browser:

```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/db8e962476c46c22fa6036746139fc38fba72d7f4a5898eddebb8c9e77a1a488
```
2. A very large text file was automatically downloaded: step_17.txt
3. At first glance, the file looked completely useless: random characters, mixed case, and no readable text.

## Solution Process
## Step 1 – Find the hint
1. I opened the browser DevTools (F12).
2. From the Network tab, I found a hint link:
```
link: <6724f5ffaf8e67375dbd93ded9e04966584dd710ae6fe63d8c896e98622317a8>; rel="hint"
```
3. Opening the hint URL:
```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/6724f5ffaf8e67375dbd93ded9e04966584dd710ae6fe63d8c896e98622317a8
```
4. The hint said that:
```
Congrats Kholoud Ibrahim!
Hint for step 17: how to find a text needle in a text haystack?
```
## Solution Process
## Step 1 – Prepare a Python Script
Since the file is very large, searching manually is not possible. I created a Python script to scan the file and search for valid SHA-256 patterns.
```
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
```
## Step 2 – Pattern Matching with Regex
1. I used the following regular expression:
```
[a-f0-9]{64}
c
2. This regex matches:
- Lowercase hexadecimal characters only
- Exactly 64 characters (SHA-256 length)

## Step 3 – Extract Possible Hashes
1. The script reads the entire file.
2. Finds all strings matching the regex.
3. Removes duplicates to get unique candidates.
4. After running the script:
```
Found 1 possible hash
```
## Step 4 – Identify the Correct Hash
The extracted hash was surrounded by random garbage text, which confirms it is intentionally hidden.
```
931e98833cc05b29df7437f0e63bdd5159fc3c2da77b4824b02b353a7b5ed131
```

## Step 5 – Revealed Content
**Hash for Step 18:**
```
931e98833cc05b29df7437f0e63bdd5159fc3c2da77b4824b02b353a7b5ed131
``` 

This hash is used to access the next challenge:
---
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/931e98833cc05b29df7437f0e63bdd5159fc3c2da77b4824b02b353a7b5ed131
---