# Step 08

## What I did
1. Opened the URL from Step 7 in the browser:

```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/c60debae5f31cab2e5ccdd4bd447b06e386b553d18c3471c43744d5b66d424f2
```
2. An image was displayed in the browser.
3. I saved the image locally, and it was named `step_8.jpg`.

## Solution Process
### Step 1 – the hint
1. By inspecting the Network tab in DevTools, I found a hint link.
```
link: <5880b62d6d70a71642930e6e86db4b29c604eee6cd9ec2f13709ca2ffb002d4f>; rel="hint"
```
2. This hash is used to access the hint
```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/5880b62d6d70a71642930e6e86db4b29c604eee6cd9ec2f13709ca2ffb002d4f
```
2. The hint said that the image contains more information than what is visible.
```
Hint for step 8:

Some images remember more than what's visible.Look closely: not at the pixels, but at the memories they carry.
```
3. This suggested that the solution is hidden inside the image file itself, not in the pixels.
---

### Step 2 – Searching inside the image file
1. I opened the terminal and navigated to the directory containing the image:
```
/mnt/c/Users/pc/OneDrive/Documents/Desktop/treasure-hunt$ cd step08
```
2. I searched for readable strings inside the image file using:
```
strings step_8.jpg | grep -E '[a-f0-9]{64}'
```
3. This command searches for 64-character hexadecimal strings inside the file.
```
next=04189cfaa85309ee291e17e241b74e740223deb6256d223f1955eb52799ba53c
```
---

## Step 8 – Revealed Content
**Hash for Step 9:**
```
04189cfaa85309ee291e17e241b74e740223deb6256d223f1955eb52799ba53c
```
This hash is used to access the next challenge:
```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/04189cfaa85309ee291e17e241b74e740223deb6256d223f1955eb52799ba53c
```