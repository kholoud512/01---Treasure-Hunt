# Step 13

## What I did
1. Opened the URL from Step 12 in the browser:

```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/3d0e5f1356c6961120df26442a44b5f8b2d20e1ba20bd350e8760a60ee473f77
```
2. The browser automatically downloaded a file named step_13.bin.
3. The file looked like random binary data, so I knew I needed to decode it properly.
```

5Congratulations Kholoud Ibrahim, you reached step 13! b�z.�p���v�J8�< �p��/�%Jo�W
```
## Solution Process
## Step 1 – Find the hint
1. I opened the browser DevTools (F12).
2. From the Network tab, I found a hint link:
```
link: <213d2ff5f1664460e69d00c4f4f08b98eedc606635059f1f133948593604478a>; rel="hint"
```
3. Opening the hint URL explained that the file was encoded using Protocol Buffers with a schema:
```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/213d2ff5f1664460e69d00c4f4f08b98eedc606635059f1f133948593604478a
```
4. The hint said that:
```
Hint for step 13:

Sometimes the schema holds the meaning.

syntax = "proto3";

message Step13 {
  required uint32 step = 1;
  required string greeting = 2;
  required bytes next = 3;
}
```
## Step 2 – Decode the file
1. I used a simple python script decode_step13.py to decode the file.
```
# Step 13 - Protobuf manual decoder (Python)

with open("step_13.bin", "rb") as f:
    data = f.read()

offset = 0
length = len(data)

print("Decoding Step 13...\n")

while offset < length:
    tag = data[offset]
    offset += 1

    field_number = tag >> 3
    wire_type = tag & 0x07

    # Field 1: step (uint32, varint)
    if field_number == 1 and wire_type == 0:
        value = 0
        shift = 0
        while data[offset] & 0x80:
            value |= (data[offset] & 0x7F) << shift
            shift += 7
            offset += 1
        value |= data[offset] << shift
        offset += 1
        print("Step:", value)

    # Field 2: greeting (string)
    elif field_number == 2 and wire_type == 2:
        size = data[offset]
        offset += 1
        value = data[offset:offset + size].decode("utf-8")
        offset += size
        print("Greeting:", value)

    # Field 3: next (bytes → hash)
    elif field_number == 3 and wire_type == 2:
        size = data[offset]
        offset += 1
        value = data[offset:offset + size].hex()
        offset += size
        print("Next hash:", value)

    else:
        break

```
2. The script reads the binary and parses fields according to the protobuf schema:
3. After running the script, I got:
```
Step: 13
Greeting: Congratulations Kholoud Ibrahim, you reached step 13!
Next hash: 6216b47a2e95701ab716facd76b34a3894103c20eb708da92ff1ba254a6fcc57
```
## Step 3 – Revealed Content
**Hash for Step 14:**
```
6216b47a2e95701ab716facd76b34a3894103c20eb708da92ff1ba254a6fcc57
```

This hash is used to access the next challenge:
---
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/6216b47a2e95701ab716facd76b34a3894103c20eb708da92ff1ba254a6fcc57
---