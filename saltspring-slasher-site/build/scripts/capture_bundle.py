#!/usr/bin/env python3
"""SSX-013: capture deployed Worker script content via Cloudflare API.
Uses the estate's surrogate credential helper (custom.cloudflare); the raw
token never touches this process's output. Writes raw response bytes to file."""
import sys, json, hashlib, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

API = "https://api.cloudflare.com/client/v4"
ACCOUNT = "243aabef9144fd3b8dd334cb19319e75"
SCRIPT = "saltspring-slasher-2026"
OUT = sys.argv[1]
META_OUT = sys.argv[2]

def get(path):
    r = urllib.request.Request(API + path, method="GET")
    add_surrogate_to_request(r, "custom.cloudflare", allowed_hosts=["api.cloudflare.com"])
    return urllib.request.urlopen(r, timeout=180)

# metadata from the scripts list (JSON); GET /scripts/{name} itself returns
# raw multipart per the connector doc, so it is not used for metadata.
with get(f"/accounts/{ACCOUNT}/workers/scripts") as resp:
    listing = read_json_response(resp)
entry = [s for s in listing.get("result", []) if s.get("id") == SCRIPT]
with open(META_OUT, "w") as f:
    json.dump(entry, f, indent=1)
print("meta ok:", listing.get("success"), "| script found in list:", bool(entry))

# script content: /content GET returned HTTP 405 on 2026-11-25; the plain
# script GET returns the raw uploaded multipart (connector doc, proven).
with get(f"/accounts/{ACCOUNT}/workers/scripts/{SCRIPT}") as resp:
    ctype = resp.headers.get("Content-Type")
    data = resp.read()
with open(OUT, "wb") as f:
    f.write(data)
print("content-type:", ctype)
print("bytes:", len(data))
print("sha256:", hashlib.sha256(data).hexdigest())
