"""Linear static FEA of the material projecting from the two original clamp faces.
Lengths mm, forces N, stresses MPa. Run from a writable directory. No controller I/O."""
import math,sys,csv
from pathlib import Path
import numpy as np
import gmsh
from skfem import MeshTet, ElementTetP1, ElementVector, Basis
from skfem.models.elasticity import linear_elasticity, lame_parameters
from scipy.sparse.linalg import splu
from threadpoolctl import threadpool_limits
a=math.radians(6)
def offset(r,t):
    return np.array([0,r*math.sin(t),-r*math.cos(t)])
def mesh(upper,h):
    gmsh.initialize()
    gmsh.option.setNumber('General.Terminal',0)
    gmsh.option.setNumber('General.NumThreads',1)
    m=gmsh.model;m.add("support");g=m.occ
    wall=32*math.cos(a)-10 if upper else 17-89*math.sin(a)
    base=g.addBox(-7.8,-4.5,-5,16.5,9,wall+5) if upper else g.addBox(-7.8,-4.5,-7,16.5,wall+4.5,12)
    if upper:
        lip=g.addBox(8.2,-4.5,wall,.5,9,24-wall)
        base=g.fuse([(3,base)],[(3,lip)])[0][0][1]
    gap=g.addBox(-3.8,-6,-8 if upper else -6,7.6,12,14)
    clearance=g.addCylinder(-9,0,0,7,0,0,1.75)
    pilot=g.addCylinder(2,0,0,8,0,0,1.30)
    obj,_=g.cut([(3,base)],[(3,i) for i in (gap,clearance,pilot)])
    g.synchronize()
    assert len(obj)==1
    vol=g.getMass(*obj[0])
    assert abs(vol-(3176.35686 if upper else 1472.69938))<.02, vol
    name="upper" if upper else "lower"
    gmsh.write(name+"-submodel.step")
    for key,val in [('Mesh.MeshSizeMax',h),('Mesh.MeshSizeMin',h*.44),('Mesh.MeshSizeFromCurvature',round(19/h)),('Mesh.Algorithm3D',1)]:
        gmsh.option.setNumber(key,val)
    m.mesh.generate(3)
    tags,xyz,_=m.mesh.getNodes()
    ids=np.zeros(tags.max()+1,dtype=int);ids[tags]=np.arange(len(tags))
    ts=ids[m.mesh.getElementsByType(4)[1]].reshape(-1,4)
    gmsh.finalize()
    return MeshTet(xyz.reshape(-1,3).T.copy(),ts.T.copy()),wall,vol
def force(upper,deg):
    t=math.radians(deg)
    # Both vectors in their respective local mount systems.
    v=offset(89,a-t)-offset(32,a) if upper else offset(32,a+t)-offset(89,a)
    return v/np.linalg.norm(v)
def system(upper,h,clamp=False):
    m,wall,vol=mesh(upper,h)
    b=Basis(m,ElementVector(ElementTetP1()),intorder=1)
    fixed=np.flatnonzero(((abs(m.p[2]-wall)<1e-6)&(m.p[0]<=8.200001))|((abs(m.p[0]-8.2)<1e-6)&(m.p[2]>wall))) if upper else np.flatnonzero(abs(m.p[1]-wall)<1e-6)
    dofs=b.nodal_dofs
    I=np.setdiff1d(np.arange(b.N),dofs[:,fixed].flatten())
    lam,mu=lame_parameters(1500.,.35)
    K=linear_elasticity(lam,mu).assemble(b)
    from pyamg import smoothed_aggregation_solver as AMG
    from scipy.sparse import bsr_matrix
    A=bsr_matrix(K[I][:,I],blocksize=(3,3))
    candidates=np.zeros((b.N,6))
    for component in range(3):
        candidates[dofs[component],component]=1
        candidates[dofs.T,3+component]=np.cross(m.p.T,np.eye(3)[component])
    approx=AMG(A,B=candidates[I],max_coarse=120)
    def solve(load):
        return approx.solve(load,tol=1e-9,accel='cg',maxiter=280)

    idx=m.boundary_facets()
    faces=m.facets[:,idx].T
    x=m.p.T[faces];c=x.mean(1)
    area=np.linalg.norm(np.cross(x[:,1]-x[:,0],x[:,2]-x[:,0]),axis=1)*.5
    rr=np.linalg.norm(x[:,:,1:],axis=2)
    nodalRadius=np.linalg.norm(c[:,1:],axis=1)
    r=np.column_stack([np.zeros(len(c)),c[:,1:]])/np.maximum(1e-12,nodalRadius[:,None])
    volfrac=b.dx.sum()/vol
    assert abs(volfrac-1)<.012
    for ang in ([0] if clamp else [-8,0,8,-13.74,13.74]):
        direction=force(upper,ang)
        f=np.zeros(b.N)
        for side,radius,share in [(-1,1.75,6.25/12.05),(1,1.30,5.80/12.05)]:
            sel=np.all(abs(rr-radius)<1e-5,axis=1)&(side*c[:,0]>3.79)
            assert abs(area[sel].sum()/(2*math.pi*radius*(4 if side<0 else 4.9))-1)<.035
            weights=np.maximum(0,r@direction)*area*sel
            tr=direction[:,None]*2*share*weights/weights.sum()/3
            for j in range(3):np.add.at(f,dofs[:,faces[:,j]],tr)
        if clamp:
            # An independent illustrative 10 N fastener load. No spring.
            f.fill(0)
            head=(np.max(abs(x[:,:,0]+7.8),axis=1)<1e-5)&(nodalRadius<2.8)
            thread=(np.max(abs(rr-1.30),axis=1)<1e-5)&(c[:,0]>3.8)
            for field,sign in [(head,1),(thread,-1)]:
                weights=area*field
                assert weights.sum()>8
                for j in range(3):np.add.at(f,dofs[0,faces[:,j]],10*sign*weights/weights.sum()/3)
            direction=np.zeros(3)
        u=np.zeros_like(f);u[I]=solve(f[I])
        resid=K@u-f
        reaction=resid[dofs[:,fixed]].sum(axis=1)
        err=np.linalg.norm(reaction+direction*2)
        assert err<1e-6 and np.max(abs(resid[I]))<1e-6
        moment=np.linalg.norm(np.cross(m.p.T,(f+resid)[dofs].T).sum(axis=0))
        assert moment<1e-5
        grad=b.interpolate(u).grad.mean(-1).transpose(2,0,1)
        strain=(grad+grad.transpose(0,2,1))*.5
        stress=lam*np.trace(strain,axis1=1,axis2=2)[:,None,None]*np.eye(3)+2*mu*strain
        dev=stress-np.trace(stress,axis1=1,axis2=2)[:,None,None]*np.eye(3)/3
        vm=np.sqrt(1.5*(dev**2).sum((1,2)))
        order=np.argsort(vm)
        p99=vm[order[np.searchsorted(np.cumsum(b.dx.sum(1)[order]),.99*b.dx.sum())]]
        movement=np.linalg.norm(u[dofs],axis=0)
        comp=u@f/(10 if clamp else 2)
        assert comp>0
        if abs(h-.60)<.001 and ang in [-8,8]:
            np.savez(('upper' if upper else 'lower')+str(ang)+'.npz',nodes=m.p.T,faces=faces,vm=vm[m.f2t[0,idx]],mov=movement,force=f[dofs].T)
        yield ['upper' if upper else 'lower',h,ang,len(m.p.T),len(vm),vol,b.dx.sum(),*direction,comp,movement.max(),p99,vm.max(),err,moment]
def main():
    clamp='--squeeze' in sys.argv
    with threadpool_limits(limits=1),open("Squeeze.csv" if clamp else "Results.csv","w") as f:
        w=csv.writer(f)
        w.writerow(('Mount,h_mm,pitch_deg,nodes,tets,CAD_mm3,mesh_mm3,nx,ny,nz,weighted_bore_displacement_mm,maximum_mm,volume_p99_von_Mises_MPa,max_element_MPa,force_residual_N,moment_residual_Nmm'.replace('weighted_bore_displacement_mm','axial_closure_mm' if clamp else 'weighted_bore_displacement_mm')).split(','))
        for upper in (False,True):
            for h in ([1.2,.85] if clamp else [1.2,.85,.60]):
                for r in system(upper,h,clamp):
                    w.writerow(r);f.flush()
                    if r[2]==8 or clamp:print(r[:5],*(round(float(v),7) for v in r[10:14]),flush=True)
if __name__=='__main__':main()
