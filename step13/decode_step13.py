# Step 13 - Protobuf manual decoder (Python)

with open("step_13.bin", "rb") as f:
    data = f.read()

offset = 0
length = len(data)

print("Decoding Step 13...\n")

while offset < length:
    tag = data[offset]
    offset += 1

    field_number = tag >> 3
    wire_type = tag & 0x07

    # Field 1: step (uint32, varint)
    if field_number == 1 and wire_type == 0:
        value = 0
        shift = 0
        while data[offset] & 0x80:
            value |= (data[offset] & 0x7F) << shift
            shift += 7
            offset += 1
        value |= data[offset] << shift
        offset += 1
        print("Step:", value)

    # Field 2: greeting (string)
    elif field_number == 2 and wire_type == 2:
        size = data[offset]
        offset += 1
        value = data[offset:offset + size].decode("utf-8")
        offset += size
        print("Greeting:", value)

    # Field 3: next (bytes → hash)
    elif field_number == 3 and wire_type == 2:
        size = data[offset]
        offset += 1
        value = data[offset:offset + size].hex()
        offset += size
        print("Next hash:", value)

    else:
        break
