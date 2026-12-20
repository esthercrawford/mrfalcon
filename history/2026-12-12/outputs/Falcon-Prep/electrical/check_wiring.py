"""Run python3 check_wiring.py from any folder. Checks logical interfaces only."""
import csv, re, xml.etree.ElementTree as ET
from pathlib import Path
base = Path(__file__).resolve().parent
rows = list(csv.DictReader((base/'wiring.csv').open()))
assert len(rows) == len({(r['Interface'], r['Position']) for r in rows})
assert all(len(r)==7 and None not in r and all(r.values()) for r in rows)
active = [r for r in rows if r['Status']!='Unused']
assert sum(r['Motion']=='Both' for r in active)==11
assert sum(r['Motion'] in ('Both','Yaw') for r in active)==17
plugs = {name:sum(r['Interface']==name for r in active) for name in ('H1','H2','H3','MP','HP')}
assert plugs == dict(H1=5,H2=4,H3=2,MP=4,HP=2)
gpios = {}
for r in active:
    node = re.search('GPIO([0-9]+)',r['Base endpoint'])
    if node:
        gpios.setdefault(int(node[1]),[]).append(r['Interface']+'.'+r['Position'])
assert gpios == {5:['T1.1'],4:['L0.3'],12:['H1.2'],11:['H1.3'],9:['H1.4'],13:['H1.5'],
                 10:['H2.3'],14:['H2.4'],1:['HY.1'],2:['HP.1'],17:['U1.1'],18:['U1.2'],
                 8:['YDRV.J1.1','PDRV.J1.1'],6:['YDRV.J1.7'],7:['YDRV.J1.8'],
                 15:['PDRV.J1.7'],16:['PDRV.J1.8']}
assert all(r['Status']=='Reserved' for r in active if r['Interface'] in ('U1','HY','HP','YDRV','PDRV','MY','MP'))
log = list(csv.DictReader((base/'bench.csv').open()))
assert len(log)>=26 and all(None not in r for r in log)
ET.parse(base/'wiring.svg')
print(f'{len(rows)} logical endpoints, {len(gpios)} GPIO assignments, {len(log)} bench rows and SVG verified.')
