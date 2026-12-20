from pathlib import Path
p=Path('outputs/Falcon-Prep/fea/solve.py')
s=p.read_text()
s=s.replace("def system(upper,h):","def system(upper,h,clamp=False):").replace('for ang in [-8,0,8,-13.74,13.74]:','for ang in ([0] if clamp else [-8,0,8,-13.74,13.74]):')
s=s.replace("        u=np.zeros_like(f);u[I]=solve(f[I])",'''        if clamp:
            # An independent illustrative 10 N fastener load. No spring.
            f.fill(0)
            head=(np.max(abs(x[:,:,0]+7.8),axis=1)<1e-5)&(nodalRadius<2.8)
            thread=(np.max(abs(rr-1.30),axis=1)<1e-5)&(c[:,0]>3.8)
            for field,sign in [(head,1),(thread,-1)]:
                weights=area*field
                assert weights.sum()>8
                for j in range(3):np.add.at(f,dofs[0,faces[:,j]],10*sign*weights/weights.sum()/3)
            direction=np.zeros(3)
        u=np.zeros_like(f);u[I]=solve(f[I])''')
s=s.replace('        comp=u@f/2','        comp=u@f/(10 if clamp else 2)').replace("def main():","def main():\n    clamp='--squeeze' in sys.argv").replace('open("Results.csv","w")','open("Squeeze.csv" if clamp else "Results.csv","w")').replace("        for upper in (True,False):","        for upper in (True,False):").replace("for h in [1.2,.85,.60]:","for h in ([1.2,.85] if clamp else [1.2,.85,.60]):").replace('r in system(upper,h):','r in system(upper,h,clamp):').replace('                    if r[2]==8:','                    if r[2]==8 or clamp:').replace("    with threadpool_limits", "    with threadpool_limits")
s=s.replace("        for upper in (True,False):", "        for upper in (True,False):").replace("w.writerow('Mount,", "w.writerow(('Mount,").replace("Nmm'.split(','))","Nmm'.replace('weighted_bore_displacement_mm','axial_closure_mm' if clamp else 'weighted_bore_displacement_mm')).split(','))")
p.write_text(s)
