from pathlib import Path
src=Path('../../../outputs/Falcon-Prep/fea/solve.py').read_text()
src=src.replace("    solve=splu(K[I][:,I].tocsc(),permc_spec='MMD_AT_PLUS_A').solve",'''    from pyamg import smoothed_aggregation_solver as AMG
    from scipy.sparse import bsr_matrix
    A=bsr_matrix(K[I][:,I],blocksize=(3,3))
    candidates=np.zeros((b.N,6))
    for component in range(3):
        candidates[dofs[component],component]=1
        candidates[dofs.T,3+component]=np.cross(m.p.T,np.eye(3)[component])
    approx=AMG(A,B=candidates[I],max_coarse=120)
    def solve(load):
        return approx.solve(load,tol=1e-9,accel='cg',maxiter=280)
''').replace('for upper in (True,False):','for upper in (False,True):').replace('else [1.2,.85,.60]', 'else [1.2,.85,.60]')
Path('alternate.py').write_text(src)
