# Step 19

## What I did
1. Opened the URL from Step 18 in the browser:

```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/975f1695b91bceb9cef7a4f6d1c851352129a67d47f6d6f4270965fd40ba9d15
```
2. A XML file was automatically downloaded: step_19.xml

## Solution Process
## Step 1 – Find the Hint
1. I opened the browser DevTools (F12).
2. From the Network tab, I found a hint link:
```
link: <e05b68a727f373eff80b509b9d888a628bdcd788340046d613bb173a745cc8b5>; rel="hint"
```
3. Opening the hint URL:
```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/e05b68a727f373eff80b509b9d888a628bdcd788340046d613bb173a745cc8b5
```
4. The hint said that:
```
Hint for step 19:

We stream telemetry records. Sixteen special sensor UUIDs encode the next hash.
For each listed UUID, count how many records have a numeric value strictly greater than the given threshold.
Each count is encoded on two bytes (0..65535). Format each count as four hex digits, and concatenate following the order below to obtain the next hash.

Part,Sensor UUID,threshold
0,9ad38784-0399-1e54-ecaa-57e9e6199dfc,841
1,067442fc-4f38-3de3-b505-52f2e1329738,878
2,a236f5f1-2cd7-e555-6b4d-ef7f073768a8,814
3,55ee12b5-b0de-c9a4-29d0-c90856b88961,816
4,997c0e8a-3d3f-f9a5-1525-d5b0d2f4cb5e,803
5,5a7df104-c157-6503-c890-c92451ed3e47,768
6,fbe188b9-02ef-c00f-0c3f-d237c47ab543,766
7,c7613b0a-4c9b-e96b-5835-0590713ccf99,775
8,0d8330e3-9fcf-7a8c-d742-915db83c2cbf,880
9,8e3ded88-1481-d4ec-102a-05c0ab00d70a,860
10,9554650b-5762-6837-f3e5-4b739c248376,763
11,8803a2fe-58e9-da58-771a-e20e2f2dc28c,874
12,00dfbb76-ef0c-2406-c2fc-0de840e76412,801
13,a35faf4a-e5f8-7444-8203-bc5b8eaefd52,835
14,298abb2c-b48e-bf81-be2d-3d7675fb76e8,861
15,36631aa0-9eb2-c3e0-5055-aed3e1eadc07,824

Note: the stream is large (~>= 15 million records). Do not load the whole file into memory — use a SAX or iterative parser.
For example, if you count 42210 values strictly above value 841 for Sensor 9ad38784-0399-1e54-ecaa-57e9e6199dfc (part 0), then the next hash target would start with a4e2 (lower case)
Another example, if you count 215 values strictly above value 824 for Sensor 36631aa0-9eb2-c3e0-5055-aed3e1eadc07 (part 15), then the next hash target would end with 00d2 (lower case, still 4 hex digits)
```

## Step 2 – Plan the Solution
1. The file is too large to load entirely into memory (~15 million records).
2. I needed a streaming parser to process XML iteratively.
3. For each <record> element:
- Extract sensor-id and <value>
- If sensor-id matches one of the 16 sensors and value > threshold, increment its counter
4. After parsing all records, convert each counter to 4-digit hex and concatenate in order to get the next hash.

## Step 4 – Implement Streaming Parser 
1. I used xml.etree.ElementTree.iterparse in Python to iterate over the XML stream without loading the entire file.
2. Example snippet:
```
import xml.etree.ElementTree as ET

XML_FILE = "step_19.xml"  

# Sensors Configuration 
SENSORS = [
    {"part": 0, "uuid": "9ad38784-0399-1e54-ecaa-57e9e6199dfc", "threshold": 841},
    {"part": 1, "uuid": "067442fc-4f38-3de3-b505-52f2e1329738", "threshold": 878},
    {"part": 2, "uuid": "a236f5f1-2cd7-e555-6b4d-ef7f073768a8", "threshold": 814},
    {"part": 3, "uuid": "55ee12b5-b0de-c9a4-29d0-c90856b88961", "threshold": 816},
    {"part": 4, "uuid": "997c0e8a-3d3f-f9a5-1525-d5b0d2f4cb5e", "threshold": 803},
    {"part": 5, "uuid": "5a7df104-c157-6503-c890-c92451ed3e47", "threshold": 768},
    {"part": 6, "uuid": "fbe188b9-02ef-c00f-0c3f-d237c47ab543", "threshold": 766},
    {"part": 7, "uuid": "c7613b0a-4c9b-e96b-5835-0590713ccf99", "threshold": 775},
    {"part": 8, "uuid": "0d8330e3-9fcf-7a8c-d742-915db83c2cbf", "threshold": 880},
    {"part": 9, "uuid": "8e3ded88-1481-d4ec-102a-05c0ab00d70a", "threshold": 860},
    {"part": 10, "uuid": "9554650b-5762-6837-f3e5-4b739c248376", "threshold": 763},
    {"part": 11, "uuid": "8803a2fe-58e9-da58-771a-e20e2f2dc28c", "threshold": 874},
    {"part": 12, "uuid": "00dfbb76-ef0c-2406-c2fc-0de840e76412", "threshold": 801},
    {"part": 13, "uuid": "a35faf4a-e5f8-7444-8203-bc5b8eaefd52", "threshold": 835},
    {"part": 14, "uuid": "298abb2c-b48e-bf81-be2d-3d7675fb76e8", "threshold": 861},
    {"part": 15, "uuid": "36631aa0-9eb2-c3e0-5055-aed3e1eadc07", "threshold": 824},
]

# initialize counters
counts = {sensor["uuid"]: 0 for sensor in SENSORS}
sensor_map = {sensor["uuid"]: sensor for sensor in SENSORS}

# Parse XML stream
print("Starting streaming parse of step_19.xml...\n")

total_records = 0

# iterparse for memory-efficient streaming
for event, elem in ET.iterparse(XML_FILE, events=("end",)):
    if elem.tag == "record":
        sensor_id = elem.attrib.get("sensor-id")
        value_elem = elem.find("value")
        if sensor_id and value_elem is not None:
            try:
                value = float(value_elem.text)
                if sensor_id in sensor_map:
                    threshold = sensor_map[sensor_id]["threshold"]
                    if value > threshold:
                        counts[sensor_id] += 1
            except ValueError:
                pass  # ignore malformed values
        total_records += 1

        # clear element to free memory
        elem.clear()

        # progress print every 1M records
        if total_records % 1_000_000 == 0:
            print(f"Processed {total_records:,} records...")

print(f"\n--- Parsing Complete ---")
print(f"Total records processed: {total_records:,}\n")

# Generate Next Hash
hash_parts = []
for sensor in SENSORS:
    cnt = counts[sensor["uuid"]]
    hex_count = hex(cnt)[2:].rjust(4, "0")  # 4 digits hex
    hash_parts.append(hex_count)

next_hash = "".join(hash_parts)

# Display Result
print("--- Sensor Counts ---")
for i, sensor in enumerate(SENSORS):
    print(f"Part {i}: Sensor {sensor['uuid']} (> {sensor['threshold']}) = {counts[sensor['uuid']]} -> {hash_parts[i]}")

print("\n--- Next Hash ---")
print(next_hash)
print("\nNext Step URL:")
print(f"https://ci.mines-stetienne.fr/courses/data/treasure-hunt/{next_hash}")
```
3. This way, memory usage stayed very low despite huge file size.
4. The script printed total records processed, and count the sensors 
5. Identify next hash

## Step 5 – Revealed Content
**Hash for Step 20:**
```
42ae3adf1d2ff8f5910c5d4d70d8a8d44cf0b2e93fb7c1aede13c6528570295d
``` 

This hash is used to access the next challenge:
---
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/42ae3adf1d2ff8f5910c5d4d70d8a8d44cf0b2e93fb7c1aede13c6528570295d
---