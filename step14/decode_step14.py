import base64

b64 = "6K7gJu9OAO+OiyWe1CFohpiPO6WLlTK/UVBVhDazvog="
decoded = base64.b64decode(b64)
print(decoded.hex())
