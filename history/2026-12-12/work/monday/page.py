from pathlib import Path
import csv,json
base=Path('outputs/Falcon-Prep')
p=base/'monday'
s=(p/'Arc.svg').read_text().replace('font-size:3.8px','font-size:3.35px').replace('Use an isolated, supported shaft and a light paper pointer. Align the shaft with the pivot, viewed end-on.','Use a supported shaft and a paper pointer. Align the shaft with the pivot, viewed end-on.').replace('Secure the sensor and magnet in a fixture. Rotate by hand with no motor attached. Never use a loose magnet.', 'Secure the sensor and magnet in a fixture. Rotate by hand. Leave motors disconnected.').replace('Set zero in the reader, hold each mark briefly and return. Repeat three times. Keep the same viewing angle.', 'Set zero, pause at each mark and return. Repeat three times from the same viewing angle.').replace('Record the sign and return error. A reversed sign can reflect mounting orientation. Check for field warnings.', 'Record sign and return error. Mount orientation can reverse the sign. Watch for field warnings.')
(p/'Arc.svg').write_text(s)
rows=list(csv.DictReader((base/'build/Receiving.csv').open()))
day2={'B08SMDY3SQ','B0B2MM1W65','B01MFA3OFA','B0D1VXPC1X','B0G4JF22YK'}
day4={'B07CXSSGF8','B08X1QMRKK','B0813Q4S6P'}
def day(r):
 if r['Group']=='Exclude':return 'Hold sealed'
 if r['ASIN'] in day2:return 'Tue 15'
 if r['ASIN'] in day4:return 'Thu 17'
 return 'Mon 14'
assert {r['ASIN'] for r in rows}>=day2|day4
rlist=sorted([[day(r),r['Item'],int(r['Packages ordered']),r['ASIN'],r['Check on receipt']] for r in rows],key=lambda r:['Mon 14','Tue 15','Thu 17','Hold sealed'].index(r[0]))
out=Path('work/monday/desk').read_text().replace('RECEIPTS',json.dumps(rlist,ensure_ascii=False))
(p/'Start.html').write_text(out)
