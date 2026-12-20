import json
for a in json.load(open('work/test_feature.json'))['result']['content']:
 t=a['text']
 print(t[:75],t[-280:])
 for l in t.splitlines():
  if 'message"' in l or 'errorString' in l:print(l[:180])
