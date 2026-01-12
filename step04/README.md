# Step 04

## What I did
1. Opened the URL from Step 3 in the browser:

```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/285204c3154a4f2392d7121d303525c70ec2b8d6a51e55ead936e241b78974c9
``` 
2. Got an error:
```
error: wrong media type
```
3. The server does not accept a standard request and responds with “wrong media type” or 406 Not Acceptable.
4. This indicates that the server expects the client to explicitly request the resource in a specific registered media type.

## Solution Process
1. I used a script (step4_solver.py) to test different IANA-registered media types.
2. The script tried around 50 media types and found that the server accepted:
```
application/vnd.collection.next+json
```
3. The server responded with a JSON collection, which contained a link for the next step:
```
--- Response Preview ---
{
  "collection": {
    "version": "1.0",
    "links": [
      {
        "rel": "next",
        "href": "https://ci.mines-stetienne.fr/courses/data/treasure-hunt/82e10be150773d45fc022c84bd4defd08b39b5cba7144a9fdb2c0e11fa227830"
      }
    ],
    "items": []
  }
}
```
4. Extracted the href value — that is the hash for Step 5.

## Step 2 - Revealed Content:

**Hash for Step 5:**
```
82e10be150773d45fc022c84bd4defd08b39b5cba7144a9fdb2c0e11fa227830
```
This hash is used to access the next challenge:
```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/82e10be150773d45fc022c84bd4defd08b39b5cba7144a9fdb2c0e11fa227830
```