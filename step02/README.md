# Step 02 

## What I did
1. Opened the URL from Step 1 in the browser:

```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/f975b22034d1911aea7026d1d2f72c8c6c23a67d58fe7185d13c1f04a30073ce
```
## The page gave me a hint:

"What you'll be looking for at this step, like all other steps, is a relevant Link Relation registered at IANA."

## Solution Process
1. I remembered that “rel=next” is used for the next document in a series.
2. I opened DevTools (F12), went to the Elements tab, and checked the <head> section.
3. Found this meta tag:
```
<meta rel="next" content="d546f2bcb37f9557b9b82263fc1f1eced66a471bfd8d15e591191f67a2cd2d1c">
```
4. The content value is the hash for Step 3.

## Step 2 - Revealed Content:

**Hash for Step 3:**
```
d546f2bcb37f9557b9b82263fc1f1eced66a471bfd8d15e591191f67a2cd2d1c
```
This hash is used to access the next challenge:
```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/d546f2bcb37f9557b9b82263fc1f1eced66a471bfd8d15e591191f67a2cd2d1c
```