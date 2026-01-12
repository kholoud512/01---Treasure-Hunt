# Step 10

## What I did
1. Opened the URL from Step 9 in the browser:

```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/3d2bd9fdd973bb3e1e5d65444964549acc46aa3a2def4245ac3990933709d3fe
```
2. An image was displayed in the browser.
3. This image contained a **barcode**.
4. By inspecting the Network tab in DevTools, I found a hint link.
```
link: <c18b9ca22c341e77aabef9e857ed0c605f9af598fcd90087b40178098743e24e>; rel="hint"
```
5. This hash is used to access the hint
```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/c18b9ca22c341e77aabef9e857ed0c605f9af598fcd90087b40178098743e24e
```
6. The hint said that the image are not meant for you but for machines.
```
Hint for step 10:

Some identifiers are not meant for you but for machines — the key is knowing which machine and which convention.
```
7. This suggested that the solution is to used online barcode reader free.
---

## Solution Process
### Step 1 – Save and inspect the barcode
1. I saved the barcode image locally.
2. The saved file was named `step_10.png`.
---

### Step 2 – Identify barcode type and decode
1. From the hint in DevTools, it suggested using a **machine-readable code scanner**.
2. I used an online barcode reader that supports multiple formats.
---

### Step 3 – Decode the barcode
1. The scanner revealed the content inside the barcode:
``
next=7718a2178d6e74ff8ce133f3fb7d13690b4cdf329100a5787ceb86f6d1d13b72
``
2. The part after `next=` is the **hash for Step 11**.
---

## Step 4 – Revealed Content
**Hash for Step 11:**
```
7718a2178d6e74ff8ce133f3fb7d13690b4cdf329100a5787ceb86f6d1d13b72
```

This hash is used to access the next challenge:
```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/7718a2178d6e74ff8ce133f3fb7d13690b4cdf329100a5787ceb86f6d1d13b72
```