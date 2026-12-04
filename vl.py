#!/usr/bin/env python3
"""Ask qwen3-vl about an image. usage: python3 vl.py <img> "<prompt>" [max_tokens]"""
import base64
import json
import sys
import urllib.request

import os
import yaml

cfg = yaml.safe_load(open('/root/.hermes/profiles/yiwen/config.yaml'))
prov = next(p for p in cfg['custom_providers'] if p['name'] == 'venus')
KEY, BASE = prov['api_key'], prov['base_url'].rstrip('/')

img, prompt = sys.argv[1], sys.argv[2]
MODEL = os.environ.get("VLM", "qwen3-vl-235b-a22b-instruct")
maxtok = int(sys.argv[3]) if len(sys.argv) > 3 else 900
b = base64.b64encode(open(img, 'rb').read()).decode()
body = json.dumps({
    "model": MODEL,
    "messages": [{"role": "user", "content": [
        {"type": "text", "text": prompt},
        {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{b}"}},
    ]}],
    "max_tokens": maxtok,
}).encode()
req = urllib.request.Request(BASE + "/v1/chat/completions", data=body,
                            headers={"Authorization": f"Bearer {KEY}",
                                     "Content-Type": "application/json"})
r = json.load(urllib.request.urlopen(req, timeout=300))
print(r["choices"][0]["message"].get("content") or "EMPTY")