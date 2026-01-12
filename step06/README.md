# Step 06

## What I did
1. Opened the URL from Step 5 in the browser:

```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/d28195b8b30be348db550e3a642692589736e3add37515425f0aca75d04d948e
``` 
2. The browser automatically downloaded a file named `step_6`.
3. The file had:
   - Could not be opened directly, unknown file type.

## Solution Process
### Step 1 – Identify the file type 
1. I opened the terminal and navigated to the directory containing the file:
``` 
/mnt/c/Users/pc/OneDrive/Documents/Desktop/treasure-hunt$ cd step06
``` 
2. I checked the first bytes of the file using: xxd -l 20 step_6
3. The output started with:
```
00000000: 504b 0304 1400 0000 0000 2150 635b 2a0a  PK........!Pc[*.
00000010: bf35 5900                                .5Y.
```
4. This sequence is the magic number of a ZIP file (PK), which means the file is actually a ZIP archive.
---

### Step 2 – Rename the file
1. Since the file is a ZIP file, I renamed it:
```
mv step_6 step_6.zip
```
---

### Step 3 – Extract the ZIP file
1. I extracted the content using:
```
unzip step_6.zip
```
---

### Step 4 – Read extracted content
1. After extracting, a file named `next.txt` appeared.
2. I opened it using:
```
cat next.txt
```
3. When I opened the file, it contained this text:.
```
Well done!

Next step is 8d7dcad24000d81fe6e60957f4a3f21a3e4ffa541aad6cdd19eab07d20d72c42
```
---

## Step 6 – Revealed Content

**Hash for Step 7:**
```
8d7dcad24000d81fe6e60957f4a3f21a3e4ffa541aad6cdd19eab07d20d72c42
```

This hash is used to access the next challenge:
```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/8d7dcad24000d81fe6e60957f4a3f21a3e4ffa541aad6cdd19eab07d20d72c42
```