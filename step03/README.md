# Step 03

## What I did
1. Opened the URL from Step 2 in the browser:

```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/d546f2bcb37f9557b9b82263fc1f1eced66a471bfd8d15e591191f67a2cd2d1c
```
## Hint for step 3: 
"next step is given as Link header."

## Solution Process
1. I noticed that this page didn’t show the hint directly on the page like the previous steps.
2. the guide said some steps hide the next hash in the HTTP Link header with rel="next" (following RFC 8288).
3. Opened DevTools, Network tab, then reloaded the page to capture the HTTP response.
4. Looked at the response headers for the page and found this line:
```
<285204c3154a4f2392d7121d303525c70ec2b8d6a51e55ead936e241b78974c9>; rel="next",
```

4. The content value is the hash for Step 3.

## Step 2 - Revealed Content:

**Hash for Step 4:**
```
285204c3154a4f2392d7121d303525c70ec2b8d6a51e55ead936e241b78974c9
```
This hash is used to access the next challenge:
```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/285204c3154a4f2392d7121d303525c70ec2b8d6a51e55ead936e241b78974c9
```