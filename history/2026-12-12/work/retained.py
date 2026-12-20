from pathlib import Path
d=Path('outputs/Falcon-Prep/retention')
s=Path('work/drive/drive.fs').read_text()
# Keep both original through bores. Add a stepped ring to the inner face after transforming each cheek.
for name,sign,num in [('idler',-1,161),('motor',1,195)]:
 k=f' if(evaluateQueryCount(context,v{num})!=1)'
 assert s.count(k)==1
 lines=[]
 def add(n,fn,args):
  lines.append(f' const {name}{n}={fn}(context,id+"{name}{n}",{args});')
  return name+n
 def c(n,x,diam,h,y=0):
  return add(n,'rod',f'vector({sign*x:.3f},{y-35},185),{diam},{h},vector(1,0,0)')
 # boss from 23.6 to 25.4, cut from 24.8 through outer face
 boss=c('Boss',24.5,21,1.8)
 body=add('Blank','joinF',f'[v{num},{boss}]')
 cuts=[c('Pocket',27.9,'seat',6.2),c('Lip',25,14.6,4)]
 cap=add('Cover','boxF',f'vector({sign*31.2},-35,185),vector(2.4,33,21),4,vector(1,0,0)')
 cc=[c('Window',31,14.6,5)]
 for i,y in enumerate([-12,12]):
  cuts.append(c('Tap'+str(i),27.5,'pilot',7,y))
  cc.extend([c('Free'+str(i),31,3.5,5,y),c('Head'+str(i),32.2,6.4,2,y)])
 add('Seat','subF',body+',['+','.join(cuts)+']')
 ring=add('Retainer','subF',cap+',['+','.join(cc)+']')
 lines.append(' if(evaluateQueryCount(context,'+ring+')!=1) throw regenError("Check '+name+' retainer");')
 lines.append(' setProperty(context,{"entities":'+ring+',"propertyType":PropertyType.NAME,"value":"'+('13' if sign<0 else '14')+'_'+name+'_retainer"});')
 s=s.replace(k,'\n'.join(lines)+'\n'+k)
s=s.replace('const yokeSet=qUnion([','const yokeSet=qUnion([idlerRetainer,motorRetainer,')
assert s.count('idlerRetainer,motorRetainer')==1
Path('outputs/FalconDrive.fs').write_text(s)
