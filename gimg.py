#!/usr/bin/env python3
"""GPT-image generation helper. usage: gimg.py <out.png> <prompt_file> [size] [ref.png] [model]"""
import base64
import json
import mimetypes
import os
import sys
import urllib.request
import uuid

import yaml

cfg = yaml.safe_load(open('/root/.hermes/profiles/yiwen/config.yaml'))
prov = next(p for p in cfg['custom_providers'] if p['name'] == 'venus')
KEY, BASE = prov['api_key'], prov['base_url'].rstrip('/')

out = sys.argv[1]
prompt = open(sys.argv[2]).read()
size = sys.argv[3] if len(sys.argv) > 3 else "1024x1536"
ref = sys.argv[4] if len(sys.argv) > 4 and sys.argv[4] != "-" else None
MODEL = sys.argv[5] if len(sys.argv) > 5 else os.environ.get("IMG", "gpt-image-2.6-sunburst")


def post(path, body):
    req = urllib.request.Request(BASE + path, data=json.dumps(body).encode(),
                                 headers={"Authorization": f"Bearer {KEY}",
                                          "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=600))


payload = {"model": MODEL, "prompt": prompt, "size": size, "n": 1}

if ref:
    b = base64.b64encode(open(ref, 'rb').read()).decode()
    r = post("/v1/images/edits",
             {**payload, "images": [{"image_url": f"data:image/png;base64,{b}"}]})
else:
    r = post("/v1/images/generations", payload)

d = r["data"][0]
if d.get("b64_json"):
    open(out, "wb").write(base64.b64decode(d["b64_json"]))
else:
    urllib.request.urlretrieve(d["url"], out)
print("ok", out, MODEL, size)