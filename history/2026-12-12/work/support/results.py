from collections import Counter
import re,json,sys
def get(n):
 t=json.load(open('work/support/'+n+'.json'))['result']['content'][0]['text']
 if 'Result:' not in t:raise ValueError(t[:240])
 r=json.loads(t.split('Result:')[1]);assert not r['notices'],str(r['notices'])[:180]
 return r['console']
if __name__=='__main__':
 t=get(sys.argv[1])
 for m in re.finditer(r'pair(\d+)\n(.*)',t):print(m[1],Counter(re.findall(r'type : (\w+)',m[2])))
 print(t[t.find('[ driver'):][:970])
