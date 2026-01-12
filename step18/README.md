# Step 18

## What I did
1. Opened the URL from Step 17 in the browser:

```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/931e98833cc05b29df7437f0e63bdd5159fc3c2da77b4824b02b353a7b5ed131
```
2. A XML file was automatically downloaded: step_18.xml

## Solution Process
## Step 1 – Find the Hint
1. I opened the browser DevTools (F12).
2. From the Network tab, I found a hint link:
```
link: <7c0a87eed10a562595c87d905739246d5f22841a8e0647423db06292a453b72d>; rel="hint"
```
3. Opening the hint URL:
```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/7c0a87eed10a562595c87d905739246d5f22841a8e0647423db06292a453b72d
```
4. The hint said that:
```
Hint for step 18:
The person we're looking for is a Biomedical engineer born in 1966.
```
## step 2 - parse the XML
1. I wrote a Python script to:
- Read step_18.xml
- Collect all members with job "Biomedical engineer"
- Match them to persons born in 1966

### Step 3: Parse XML and Find Candidates
- Parsed the XML file using `xml.etree.ElementTree`
- Searched for members with job "Biomedical engineer"
- Cross-referenced with persons born in 1966

### Step 4: Validate Candidates
- Attempted automated validation using Python requests
- Encountered 401 Unauthorized errors (authentication required)
```
import xml.etree.ElementTree as ET
import requests
import time

XML_FILE = "step_18.xml"
BASE_URL = "https://ci.mines-stetienne.fr/courses/data/treasure-hunt/"
JOB_TITLE = "Biomedical engineer"
BIRTH_YEAR = "1966"
TIMEOUT = 15  # Increased timeout
MAX_RETRIES = 1  # Only 1 attempt per candidate

# AUTHENTICATION
AUTH_HEADER = "Basic Y3BzMjIwMjQ6Y3BzMjIwMjQ="

print(f"\n=== Step 18: Finding {JOB_TITLE} Born in {BIRTH_YEAR} ===\n")

# Parse XML
tree = ET.parse(XML_FILE)
root = tree.getroot()

# Extract members and persons
members = {m.attrib["id"]: m.attrib.get("job", "") for m in root.iter("member")}
persons = {p.attrib["id"]: p.attrib for p in root.iter("person")}

# find candidates
candidates = []
for mid, job in members.items():
    if job.lower() == JOB_TITLE.lower():
        person = persons.get(mid)
        if person and person.get("birthdate", "").startswith(BIRTH_YEAR):
            candidates.append({
                "id": mid,
                "name": person.get("name", "Unknown"),
                "birthdate": person.get("birthdate", ""),
                "hash": person.get("next", "")
            })

print(f"Found {len(candidates)} candidate(s) born in {BIRTH_YEAR} with job '{JOB_TITLE}'\n")

# Validate Candidates on Server
print("Validating candidates...\n")

valid_person = None

for i, person in enumerate(candidates, 1):
    url = BASE_URL + person["hash"]
    print(f"[{i}/{len(candidates)}] {person['name']} ({person['birthdate']}) ... ", end="", flush=True)

    try:
        # Add Basic Authentication header
        headers = {
            "Authorization": AUTH_HEADER,
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
        
        # Use GET instead of HEAD, with stream=True to avoid downloading full content
        response = requests.get(url, headers=headers, timeout=TIMEOUT, stream=True)
        
        if response.status_code == 200:
            print(f"✓ VALID (Status {response.status_code})")
            valid_person = person
            break
        elif response.status_code == 404:
            print(f"✗ Not Found (Status {response.status_code})")
        elif response.status_code == 401:
            print(f"✗ Unauthorized (Status {response.status_code})")
        else:
            print(f"✗ Status {response.status_code}")

    except requests.exceptions.Timeout:
        print(f"Timeout (>{TIMEOUT}s) - Server not responding")
        
    except requests.exceptions.ConnectionError:
        print(f"Connection Error - Network issue")
        
    except requests.exceptions.RequestException as e:
        print(f"Error: {str(e)[:60]}")

# Display Result
print("\n" + "=" * 70)

if valid_person:
    print("=== ✓ CORRECT PERSON FOUND ===")
    print("=" * 70)
    print(f"Name      : {valid_person['name']}")
    print(f"Birthdate : {valid_person['birthdate']}")
    print(f"ID        : {valid_person['id']}")
    print(f"\nNext Hash : {valid_person['hash']}")
    print(f"Next URL  : {BASE_URL}{valid_person['hash']}")
else:
    print("=== VALIDATION ISSUES DETECTED ===")
    print("=" * 70)
    print("\n All candidates found:")
    for i, person in enumerate(candidates, 1):
        print(f"\n[{i}] {person['name']} ({person['birthdate']})")
        print(f"    Hash: {person['hash']}")
        print(f"    URL: {BASE_URL}{person['hash']}")
    
    print("   the timeout may be due to server/network issues.")
    
print("=" * 70)
```
2. The script printed all possible candidates
3. Identify Correct Person, After manual check, the correct candidate was:
```
Alexander Norman (1966-09-25)
Next Hash: 975f1695b91bceb9cef7a4f6d1c851352129a67d47f6d6f4270965fd40ba9d15
```
## Step 5 – Revealed Content
**Hash for Step 19:**
```
975f1695b91bceb9cef7a4f6d1c851352129a67d47f6d6f4270965fd40ba9d15
``` 

This hash is used to access the next challenge:
---
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/975f1695b91bceb9cef7a4f6d1c851352129a67d47f6d6f4270965fd40ba9d15
---