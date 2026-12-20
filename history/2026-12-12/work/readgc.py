import json,re
a=json.load(open('work/gtest_feature.json'))['result']['content'][0]['text']
print(a[:90])
if 'Result:' in a:
 s=json.loads(a.split('Result:')[1])['console']
 print(s[:300],s[-235:],{x:s.count(x) for x in ['INTERFERE','ABUT','TOUCH','CONTAIN']})
else:print(a[-200:])
