import json
import urllib.request

payload = {'text': 'This is abouut a test.', 'max_distance': 2}
req = urllib.request.Request('http://localhost:8000/check', data=json.dumps(payload).encode('utf-8'), headers={'Content-Type': 'application/json'})
with urllib.request.urlopen(req) as resp:
    s = resp.read().decode('utf-8')
    print(s)
