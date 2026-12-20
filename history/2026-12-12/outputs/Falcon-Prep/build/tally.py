"""Check screw counts and update a receiving list after comparing kit contents."""
import csv
from pathlib import Path
from collections import Counter
d=Path(__file__).resolve().parent
counts=Counter()
for r in csv.DictReader((d/'Fasteners.csv').open()): counts[r['Under-head target']]+=int(r['Qty'])
assert sum(counts.values())==39
for k,v in sorted(counts.items()): print(k, v, 'installed,', v+2, 'including two proposed spares')
