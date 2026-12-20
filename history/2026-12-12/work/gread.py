import json
s=open('work/falcon.fs').readlines()
for a in json.load(open('work/gtest_feature.json'))['result']['content']:
 t=a['text']
 if 'notices:' in t:
  for v in json.loads(t.split('notices:')[1])[:3]:
   print(v['message'],[s[x['line']-1][:95] for x in v['stackTrace'] if x.get('topLevel')=='const falconG'])
 else:print(t[-960:])
