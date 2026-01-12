# Step 12

## What I did
1. Opened the URL from Step 11 in the browser:

```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/9e0be3a39eb7de60916097acaec125ae2a236b555c8aa05edd407b0dda15d893
```
2. The page displayed a string that looked like a SHA-256 hash.
```
3d0е5f1​356c6961120df26442а44​b5f8b2d20е1bа20bd350е8​760а60ее473f77
```
3. However, the string length was not 64 characters, which is unusual for a SHA-256 hash.
4. This indicated that the text was obfuscated.

## Solution Process
## Step 1 – Find the hint
1. I opened the browser DevTools (F12).
2. From the Network tab, I found a hint link:
```
link: <8d2fbac1cb8df7d7fc7f2698bad645d2f07558e564da81801ff13567552a7f6b>; rel="hint"
```
3. I opened the hint URL, This hash is used to access the hint:
```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/8d2fbac1cb8df7d7fc7f2698bad645d2f07558e564da81801ff13567552a7f6b
```
4. The hint said that:
```
Hint for step 12:

Some of what you see isn't really what's there, or there's more than what you see.
The truth lies in the bytes
Try checking code points, removing invisible characters, normalize characters. Remember you need [0-9a-f]{64}.
```
- Some characters are invisible
- Some characters only look like normal letters
- The real solution is found by looking at the bytes, not just what is visible
---

## Step 2 – Clean the string
1. I copied the string and cleaned it by:
- Removing invisible characters
- Replacing look-alike letters (like Cyrillic а, е) with normal a, e
2. After cleaning, I made sure the result:
- Contains only [0-9a-f]
- Has exactly 64 characters

---
3d0e5f1356c6961120df26442a44b5f8b2d20e1ba20bd350e8760a60ee473f77
---

## Step 3 – Revealed Content
**Hash for Step 13:**
---
3d0e5f1356c6961120df26442a44b5f8b2d20e1ba20bd350e8760a60ee473f77
---

This hash is used to access the next challenge:
---
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/3d0e5f1356c6961120df26442a44b5f8b2d20e1ba20bd350e8760a60ee473f77
---
