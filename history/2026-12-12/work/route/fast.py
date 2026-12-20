from pathlib import Path
p=Path('work/route/path0.py')
s=p.read_text().replace('import trimesh','import trimesh').replace(' fcl,',' vtk,')
s=s[:s.index(' a=fcl')] + ''' from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray
 pts=vtk.vtkPoints();pts.SetData(numpy_to_vtk(np.ascontiguousarray(m.vertices,dtype=np.float64),deep=True))
 cells=vtk.vtkCellArray();cells.SetCells(len(m.faces),numpy_to_vtkIdTypeArray(np.c_[np.full(len(m.faces),3,dtype=np.int64),m.faces].ravel(),deep=True))
 data=vtk.vtkPolyData();data.SetPoints(pts);data.SetPolys(cells);o=vtk.vtkCellLocator();o.SetDataSet(data);o.BuildLocator()
 models.append((k,o,m.bounds))
''' +s[s.index('# Control'):]
s=s.replace('1,.26,-13,-7,181','1,.26,-13,-3,181').replace('1,.55,-13,-6,196','1,.55,-13,-4,196').replace('1,.89,-17,-6,212','1,.84,-15,-6,214').replace('-28,-12,222','-26,-12,228').replace('-32,-26,228','-32,-26,229').replace('-44,-40,220','-46,-42,220').replace('-57,-45,202','-57,-46,202').replace('-53,-47,183','-54,-48,181').replace('-34,-54,166','-38,-60,163').replace('-14,-60,156','-18,-63,155').replace('-6,1,168','-8,1,168').replace('-6,3,181','-7,3,181').replace('-26,-54,218','-26,-50,222').replace('17,-51,231','15,-51,230').replace('26,-54,218','26,-51,222')
s=s[:s.index(' for a,b in zip')] + ''' step=.6
 pp=c(np.linspace(0,t[-1],int(t[-1]/step)+2))
 rel=[tm.transform_points(pp,np.linalg.inv(matrix(y if g else 0,p if g==2 else 0))) for g in range(3)]
 a=vtk.reference(0);b=vtk.reference(0);ds=vtk.reference(0.0);near=[0.]*3
 for k,o,(mn,ma) in models:
  if k=={'left':'v611','right':'v696'}.get(n):continue
  xyz=rel[group[k]]; cap=rad+min(4,max(1.5,best))
  mask=((xyz>=mn-cap)&(xyz<=ma+cap)).all(axis=1)
  for x in xyz[mask]:
   if not o.FindClosestPointWithinRadius(x,cap,near,a,b,ds):continue
   dist=math.sqrt(float(ds))-rad
   if dist<best:best=dist;hit=k
   if dist<1.2 and (k not in contacts or dist<contacts[k][0]):contacts[k]=(round(float(dist),3),np.round(x,1).tolist())
''' + s[s.index(' if debug'):]
s=s[:s.index('  obs=[]')]+s[s.index('  for n in paths:'):]
s=s.replace(' or best<0',' or (best<0 and (p in [-8,0,8] and y==0))')
Path('work/route/fastpath.py').write_text(s)
