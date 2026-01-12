# Step 1

## What I did
1. I used this Command:

```bash
echo https://ci.mines-stetienne.fr/courses/data/treasure-hunt/$(echo -n ext.k.ibrahim@etu.emse.fr | sha256sum | cut -d' ' -f1)
```

## Result
The command generated the following URL:

```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/bce6d76c5342096ecffde1d1b41e60fd30527961237f2231a857ff00d5118b58
```

## Solution Process

1. I opened it in my browser.
2. The page looked almost empty, so I opened DevTools (F12) and checked the page source.
3. I found hidden content in the HTML.

## Step 1 - Revealed Content

**Hash for Step 2:**
```
f975b22034d1911aea7026d1d2f72c8c6c23a67d58fe7185d13c1f04a30073ce
```

This hash is used to access the next challenge:
```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/f975b22034d1911aea7026d1d2f72c8c6c23a67d58fe7185d13c1f04a30073ce
```