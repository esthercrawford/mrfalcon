from pathlib import Path
p=Path('outputs/Falcon-Prep/dynamics/review.py')
s=p.read_text()
s=s.replace('PIVOT = (0., -35., 185.)','')
s=s.replace('def cog(parts):','''def overlay(parts,path):
    """Replace masses from checks/Head.csv or a two-column Part,Estimated g file."""
    head={p.name:p for p in parts if p.group=='head'}
    seen=set()
    with open(path,encoding='utf-8-sig') as file:
        for row in csv.DictReader(file):
            k=row['Part']
            m=float(row['Estimated g'])
            if not isfinite(m) or m<0 or k in seen:raise ValueError('Invalid or duplicate mass for '+k)
            seen.add(k)
            if k not in head:
                if m==0:continue
                raise ValueError('Unknown moving part '+k)
            v=head[k]
            v.m=m
            for axis in 'XYZ':
                val=row.get(axis+' mm','')
                if val.strip():
                    n=float(val)
                    if not isfinite(n):raise ValueError('Invalid coordinate')
                    setattr(v,axis.lower(),n)
    if not seen or sum(v.m for v in head.values())<=0:raise ValueError('Empty overlay')

def cog(parts):''')
s=s.replace('    if args.grams:', '''    if args.head:overlay(parts,args.head)
    if args.grams:''')
s=s.replace("    print('Static sensitivity",'''    print('Equivalent Y pitch-axis shift to center the mass at neutral (mm)  %+.3f'%y)
    print('Neutral gravity slope %.5f N m/rad'%(m*z*G*1e-6))
    print('Static sensitivity''')
s=s.replace('    p.add_argument(\'--grams\'',"""    p.add_argument('--head',type=Path,help='Override per-part mass with a Head.csv copy')
    p.add_argument('--grams'""")
s=s.replace("if k!='mass'","if k not in ('mass','head')")
p.write_text(s)
