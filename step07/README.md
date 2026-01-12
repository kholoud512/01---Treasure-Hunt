# Step 07

## What I did
1. Opened the URL from Step 6 in the browser:

```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/8d7dcad24000d81fe6e60957f4a3f21a3e4ffa541aad6cdd19eab07d20d72c42
```
2. The browser automatically downloaded a file named `step_7`.
3. The file had:
   - Could not be opened directly, unknown file type

## Solution Process
### Step 1 – Identify the file type 
1. I opened the terminal and navigated to the directory containing the file:
```
/mnt/c/Users/pc/OneDrive/Documents/Desktop/treasure-hunt$ cd step07
```
2. I checked the first bytes of the file using: xxd -l 20 step_7
3. The output started with:
```
00000000: 8950 4e47 0d0a 1a0a 0000 000d 4948 4452  .PNG........IHDR
00000010: 0000 026c                                ...l
```
4. This sequence is the magic number of a PNG image file, which means the file is actually an image.
---

### Step 2 – Rename and open the image
1. Since the file is a PNG image, I renamed it:
```
mv step_7 step_7.png
```
2. I opened the image using an image viewer.
---

### Step 3 – Visual inspection of the image
1. The image contained many lines of text.
2. Most of the lines had random characters.
3. Only one line contained valid hexadecimal characters (0-9 and a-f).
4. I carefully inspected the image and identified the hexadecimal line.
The valid hexadecimal line was:
```
c60debae5f31cab2e5ccdd4bd447b06e386b553d18c3471c43744d5b66d424f2
```
---

## Step 7 – Revealed Content
**Hash for Step 8:**
```
c60debae5f31cab2e5ccdd4bd447b06e386b553d18c3471c43744d5b66d424f2
```
This hash is used to access the next challenge:
```

https://ci.mines-stetienne.fr/courses/data/treasure-hunt/c60debae5f31cab2e5ccdd4bd447b06e386b553d18c3471c43744d5b66d424f2
```