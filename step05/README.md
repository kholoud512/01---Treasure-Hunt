# Step 05

## What I did
1. Opened the URL from Step 4 in the browser:

```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/82e10be150773d45fc022c84bd4defd08b39b5cba7144a9fdb2c0e11fa227830
``` 
2. The file was automatically downloaded.
3. The file didn’t have an extension and had an unusual media type, but I saved it as `step5_file`.
4. When I opened the file in a text editor, it contained this text:
``` 
Congratulations Kholoud Ibrahim, you've reached Step 5!

This file might look strange because it has no extension
and is served with an unusual media type.

82e10be150773d45fc022c84bd4defd08b39b5cba7144a9fdb2c0e11fa227830

Your next step is the SHA256 of this file.
``` 

## Solution Process
1. On Ubuntu, I used the command line tool `sha256sum` to calculate the hash of the file:
```
sha256sum step5_file
```
2. The output gave me the SHA256 hash of the file content.
```
d28195b8b30be348db550e3a642692589736e3add37515425f0aca75d04d948e  step_5
```
3. This hash will be used for Step 6.
4. or Using Command Line Tools
**Python:**
```
import hashlib

# Open the file in binary read mode
with open("step_5", "rb") as f:
    file_bytes = f.read()  # Read all bytes from the file
    sha256_hash = hashlib.sha256(file_bytes).hexdigest()  # Compute SHA256 hash and convert to hex string

# Print the SHA256 hash
print(sha256_hash)
```

## Step 2 - Revealed Content:

**Hash for Step 6:**
```
d28195b8b30be348db550e3a642692589736e3add37515425f0aca75d04d948e
```
This hash is used to access the next challenge:
```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/d28195b8b30be348db550e3a642692589736e3add37515425f0aca75d04d948e
```


