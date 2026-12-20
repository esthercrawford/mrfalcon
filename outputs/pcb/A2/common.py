from collections import defaultdict
from math import dist
import csv,json
pads=[];bom={};nets=defaultdict(list)
def row(ref,desc,x,y,labels,dx=0,dy=2.54,dr=1,d=1.55):
 bom[ref]=desc
 for i,n in enumerate(labels.split()):
  a,b=round(x+i*dx,4),round(y+i*dy,4)
  pads.append((ref,i+1,a,b,n,dr,d))
  if n!='-':nets[n].append((a,b))
from pathlib import Path
root=Path.cwd()
name=root.name
boxes={}
def body(ref,x,y,w,h,z):boxes[ref]=(x-w/2,y-h/2,x+w/2,y+h/2,z)
def hole(r,x,y):
 row(r,'NPTH M2.5 nylon',x,y,'-',0,0,2.8,6)
 body(r,x,y,6,6,3)
def tail(r,desc,x,y,n):
 row(r,desc,x,y,n,2,0,.9,1.5)
 k=len(n.split())
 body(r,x+k-1,y,2*k,2.5,6)
def export():
 for file,rows in [('Pins.csv',[['Ref','Pin','x_mm','y_mm','Net','Drill','Pad']]+pads),('BOM.csv',[['Ref','Description']]+list(bom.items()))]:
  with open(file,'w') as f:csv.writer(f).writerows(rows)
 json.dump(boxes,open('bodies.json','w'))
