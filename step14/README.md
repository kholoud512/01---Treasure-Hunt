# Step 14

## What I did
1. Opened the URL from Step 13 in the browser:

```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/6216b47a2e95701ab716facd76b34a3894103c20eb708da92ff1ba254a6fcc57
```
2. The page displayed a message:
```
Step 14
You're doing well so far Kholoud Ibrahim!

Hint for step 14: The binary truth lives in the source.
```
3. This suggested that the hidden data is inside the HTML source code.

## Solution Process
## Step 1 – View Page Source
1. I right-clicked, then View Page Source.
2. In the <head> section, I found a <script> tag with Base64 data:
```
<script id="next" type="text/plain">
  data:application/octet-stream;base64,6K7gJu9OAO+OiyWe1CFohpiPO6WLlTK/UVBVhDazvog=
</script>
```

## Step 2 – Extract Base64 String
1. Copied the Base64 string:
```
6K7gJu9OAO+OiyWe1CFohpiPO6WLlTK/UVBVhDazvog=
```
## Step 3 – Decode the file
1. I used a simple python script decode_step14.py to decode the file.
```
import base64

b64 = "6K7gJu9OAO+OiyWe1CFohpiPO6WLlTK/UVBVhDazvog="
decoded = base64.b64decode(b64)
print(decoded.hex())
```
2. The script reads the binary and parses fields according to the protobuf schema:
3. After running the script, I got the output was a 32-byte hexadecimal hash::
```
e8aee026ef4e00ef8e8b259ed4216886988f3ba58b9532bf5150558436b3be88
```

## Step 4 – Validate Result
1. Checked length: 32 bytes, which is correct for SHA-256.
2. Converted to hex, then 64 characters, and give us a valid hash.

## Step 3 – Revealed Content
**Hash for Step 15:**
```
e8aee026ef4e00ef8e8b259ed4216886988f3ba58b9532bf5150558436b3be88
```

This hash is used to access the next challenge:
---
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/e8aee026ef4e00ef8e8b259ed4216886988f3ba58b9532bf5150558436b3be88
---
