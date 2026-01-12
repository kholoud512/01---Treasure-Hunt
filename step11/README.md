# Step 11

## What I did
1. Opened the URL from Step 10 in the browser:

```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/7718a2178d6e74ff8ce133f3fb7d13690b4cdf329100a5787ceb86f6d1d13b72
```
2. The browser automatically downloaded a file named `step_11.bin`.
3. The file contained what looked like random binary data.  
```
�㣞��`�`����%�*#kU\��^�@{
�ؓ
```
## Solution Process
### Step 1 – Analyze the file
1. I checked the file size:
```
ls -l step_11.bin
```
- It was **32 bytes**: exactly 256 bits, same size as a SHA-256 hash.
2. SHA-256 hashes are usually **in hexadecimal** (64 characters), not raw binary bytes.
```
-rwxrwxrwx 1 kholoud kholoud 32 Jan 11 23:53 step_11.bin
```
3. This suggested I need to **convert the binary file to hexadecimal**.
---

### Step 2 – Convert binary to hexadecimal
1. I used a simple command to view the binary as hex:
```
xxd -p step_11.bin
```
2. This output gave me a 64-character hexadecimal string, which is the SHA-256 hash:
```
9e0be3a39eb7de60916097acaec125ae2a236b555c8aa05edd407b0dda15d893
```
3. Each byte (0-255) is converted to two hexadecimal digits (00-ff).
---

## Step 3 – Revealed Content
**Hash for Step 12:**
```
9e0be3a39eb7de60916097acaec125ae2a236b555c8aa05edd407b0dda15d893
```

This hash is used to access the next challenge:
```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/9e0be3a39eb7de60916097acaec125ae2a236b555c8aa05edd407b0dda15d893
```