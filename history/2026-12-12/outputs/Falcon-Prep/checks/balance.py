"""Use python3 balance.py [copy-of-Head.csv]. mm and grams, origin as in I."""
from pathlib import Path
import math,csv,sys
def predict(rows):
    m=sum(r[0] for r in rows)
    y,z=[sum(r[0]*r[i] for r in rows)/m for i in (1,2)]
    a=math.degrees(math.atan2(-z,y))
    tests=[d for d in [-10,0,12,a-180,a,a+180] if -10<=d<=12]
    torques=[abs(m*.00980665*(y*math.cos(math.radians(d))-z*math.sin(math.radians(d)))) for d in tests]
    print(f'{m:.2f} g, Y {y:+.2f}, Z {z:+.2f} mm relative to pivot. Peak {max(torques):.2f} mN m at {tests[torques.index(max(torques))]:.2f} degrees.')
    return m,y,z
if __name__=='__main__':
    with open(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('Head.csv')) as f:
        rows=[(float(r['Estimated g']),float(r['Y mm'])+35,float(r['Z mm'])-185) for r in csv.DictReader(f)]
    assert all(math.isfinite(x) for r in rows for x in r) and min(r[0] for r in rows)>=0 and sum(r[0] for r in rows)>0
    print('Original')
    m,y,z=predict(rows)
    print('Hypothetical horizontal pivot move to nominal center of gravity')
    predict([(m,0,z)])
    print('Hypothetical 5 g extra at the light')
    predict(rows+[(5,-44.05,-51)])
