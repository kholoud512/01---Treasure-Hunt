#!/usr/bin/env python3
import requests
import sys

# Around 50 common IANA media types
media_types = [
    "application/atom+xml", "application/ecmascript", "application/javascript",
    "application/json", "application/javascript+json", "application/json-patch+json",
    "application/merge-patch+json", "application/ld+json", "application/xml",
    "application/xhtml+xml", "application/rss+xml", "application/font-woff",
    "application/vnd.api+json", "application/vnd.collection.next+json",
    "application/vnd.google-earth.kml+xml", "application/vnd.oasis.opendocument.text",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    "application/vnd.ms-excel", "application/vnd.ms-powerpoint",
    "application/vnd.ms-fontobject", "application/x-www-form-urlencoded",
    "audio/basic", "audio/midi", "audio/mpeg", "audio/ogg", "audio/webm",
    "image/gif", "image/jpeg", "image/png", "image/svg+xml", "image/webp",
    "multipart/form-data", "multipart/byteranges", "multipart/mixed",
    "text/csv", "text/css", "text/html", "text/javascript", "text/plain",
    "text/xml", "video/mpeg", "video/ogg", "video/mp4", "video/webm",
    "application/x-abiword", "application/x-freearc", "application/x-bzip",
    "application/x-bzip2", "application/x-cdf", "application/x-compressed",
    "application/x-cpio"
]

# Get URL or hash from command line
if len(sys.argv) != 2:
    print(f"Usage: python {sys.argv[0]} <hash_or_url>")
    sys.exit(1)

url_or_hash = sys.argv[1]

# If user gives just a hash, build the full URL
if not url_or_hash.startswith("http"):
    url = f"https://ci.mines-stetienne.fr/courses/data/treasure-hunt/{url_or_hash}"
else:
    url = url_or_hash

print(f"Testing around 50 media types for URL: {url}\n")

found = False
for mt in media_types:
    headers = {"Accept": mt}
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            print(f"✓ SUCCESS! Media type accepted: {mt}")
            try:
                data = response.json()
                # Try to extract next link from JSON collection
                next_link = data.get("collection", {}).get("links", [])[0].get("href")
                if next_link:
                    print(f"Next step URL found: {next_link}")
                else:
                    print("No next link in response JSON.")
            except Exception:
                print("Response is not JSON or could not parse JSON.")
            found = True
            break
        else:
            print(f"x Failed: {mt} (Status: {response.status_code})")
    except Exception as e:
        print(f"! Error with media type {mt}: {e}")

if not found:
    print("\nNo supported media type found. You might need to add more types.")
