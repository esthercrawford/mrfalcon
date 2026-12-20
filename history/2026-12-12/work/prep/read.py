import json,sys
s=json.load(open('work/prep/test_feature.json'))['result']['content'][0]['text']
if 'Result:' in s:
 a=json.loads(s.split('Result:')[1])['console'];open('work/prep/'+sys.argv[1]+'.txt','w').write(a);print(a[:190],a[-380:])
else: print(s[:130],s[-240:])
