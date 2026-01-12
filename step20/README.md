# Step 20

## What I did
1. Opened the URL from Step 19 in the browser:

```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/42ae3adf1d2ff8f5910c5d4d70d8a8d44cf0b2e93fb7c1aede13c6528570295d
```
2. The hint appeared directly on the webpage, The hint said:
```
Step 20
This is the final step!
Copy this code to prove you reached this point: 42ae3adf1d2ff8f5910c5d4d70d8a8d44cf0b2e93fb7c1aede13c6528570295d

Your exit key is the SHA-256 hash of the winner's email.
```
## Solution Process
## Step 1 - Plan the Solution
1. The actions log is likely in JSON format embedded in the page.
2. To find the winner:
- Either copy the JSON from the page and parse it in Python, or
- Use the browser console to iterate over actions and find WinAction.
3. Extract the winner’s SHA-256 hash — this is the exit key for Step 21.

## Step 2 – Implement Solution (Python)
1. copied the JSON from the page:
2. Example snippet:
```
import json
import hashlib

# Your JSON-LD data (paste the content here)
json_data = '''
# Paste JSON data from the page
'''

data = json.loads(json_data)

# Find the final action (the one with no next_action)
final_actions = []
for item in data['@graph']:
    if item.get('@type') in ['WinAction', 'LoseAction', 'TieAction']:
        if 'next_action' not in item:
            final_actions.append(item)

print("Final actions without next_action:")
for action in final_actions:
    print(f"Action ID: {action['@id']}")
    print(f"Type: {action['@type']}")
    if action['@type'] == 'WinAction':
        print(f"Winner: {action['winner']}")
    print()

# Find the winner's person object
winner_id = None
for action in final_actions:
    if action.get('@type') == 'WinAction':
        winner_id = action.get('winner')
        break

if winner_id:
    # Find the person with this ID
    for item in data['@graph']:
        if item.get('@id') == winner_id:
            email = item.get('email')
            name = item.get('name')
            print(f"Winner: {name}")
            print(f"Email: {email}")
            
            # Calculate SHA-256 hash
            if email:
                hash_value = hashlib.sha256(email.encode()).hexdigest()
                print(f"SHA-256 hash: {hash_value}")
                print(f"\nYour exit key is: {hash_value}")
```
3. The script printed Winner Info and Exit Key:
```
Winner: Lisa Rubio
Email: pamelasullivan@yahoo.com
SHA-256 hash: 9c40ec273770bf2a84c91b8b46c0feee93225fd9d5b1afec13a7417e12dbc957

Your exit key is: 9c40ec273770bf2a84c91b8b46c0feee93225fd9d5b1afec13a7417e12dbc957
```
## Step 3 – Revealed Content
**Exit key:**
```
9c40ec273770bf2a84c91b8b46c0feee93225fd9d5b1afec13a7417e12dbc957
``` 