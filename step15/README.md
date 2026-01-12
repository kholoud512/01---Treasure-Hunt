# Step 15

## What I did
1. Opened the URL from Step 14 in the browser:

```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/e8aee026ef4e00ef8e8b259ed4216886988f3ba58b9532bf5150558436b3be88
```
2. The page displayed a PDF file:
```
Step 15
Hint for step 15: how would you check who authored this file?
```
3. From the hint, I understood that the hidden data is inside PDF metadata (document properties):
- Producer
- Author 
- Creator 
- CreationDate 
- ModDate 
- Title 
- Keywords

## Solution Process
## Step 1 – Download the PDF
1. Downloaded the PDF using the browser or a script (Node.js/Python).
2. Saved it as step_15.pdf.

## Step 2 – Extract Metadata
1. Opened the PDF in binary view or used a script to extract metadata.
2. Found the raw values:
```
Author (Maxime\040Lefrancois)
Keywords (next\075b07f119a01628344bc7c5ce0df1349c21cb3be7bb719122792484a8e3226f0d8)
```

## Step 3 – Clean Metadata
1. Converted octal escapes:
- \040 → space ( )
- \075 → equals (=)
2. After cleaning:
```
Author: Maxime Lefrancois
Keywords: next=b07f119a01628344bc7c5ce0df1349c21cb3be7bb719122792484a8e3226f0d8
```

## Step 4 – Extract Hash
1. From the Keywords field, the hash is everything after next=:
```
b07f119a01628344bc7c5ce0df1349c21cb3be7bb719122792484a8e3226f0d8
```
2. Hash length: 32 bytes, which is correct for SHA-256.
3. All characters in [0-9a-f], it was valid hex.

## Step 3 – Revealed Content
**Hash for Step 16:**
```
b07f119a01628344bc7c5ce0df1349c21cb3be7bb719122792484a8e3226f0d8
```

This hash is used to access the next challenge:
---
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/b07f119a01628344bc7c5ce0df1349c21cb3be7bb719122792484a8e3226f0d8
---
