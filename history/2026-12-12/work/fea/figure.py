from matplotlib import use
use('Agg')
import matplotlib.pyplot as pl
from matplotlib.collections import PolyCollection
import numpy as np, matplotlib.colors as mc, matplotlib as mpl
from pathlib import Path
import csv,sys
from matplotlib.patches import FancyBboxPatch
pl.rcParams['font.family']='DejaVu Sans'
out=Path('../../outputs/Falcon-Prep/fea')
ink='#193844';green='#14665f';bg='#f8f7f2';scheme=mc.LinearSegmentedColormap.from_list('Scale',['#12365b','#125e88','#159897','#8ecf9a','#ffe174','#f59341','#bf402e'])
fig=pl.figure(figsize=(12,7.35),facecolor=bg)
def text(x,y,s,size=11,color=ink,bold=False,align='left'):
 fig.text(x,y,s,fontsize=size,color=color,fontweight='bold' if bold else 'regular',ha=align,va='center')
text(.045,.944,'MR FALCON     /     NECK SUPPORT                                      LINEAR STATIC FEA',10,green,True)
text(.045,.871,'How far do the spring mounts bend?',25,ink,True)
text(.045,.812,'The colors show predicted movement under a 2 N pull. Both mounts are shown at the 8° chin-up position.',11)
data=[np.load(n+'-8.npz') for n in ['upper','lower']]
vmax=np.ceil(max(d['mov'].max()*1000 for d in data)*2)/2
norm=mc.Normalize(0,vmax)
for i,d in enumerate(data):
 left=.046+.47*i
 fig.add_artist(FancyBboxPatch((left,.235),.44,.51,boxstyle='round,pad=0.009,rounding_size=0.016',facecolor='white',linewidth=.65,edgecolor='#dcded9',transform=fig.transFigure,zorder=-1))
 text(left+.016,.698,['Moving mount','Base mount'][i],14,ink,True)
 text(left+.418,.698,'%.2f µm peak'%(d['mov'].max()*1000),12,green,True,'right')
 ax=fig.add_axes([left,.303,.44,.357]);ax.set_aspect('equal');ax.axis('off')
 p=d['nodes'];f=d['faces']
 view=np.array([-1.,-.68,-.38 if not i else .59])
 view/=np.linalg.norm(view)
 X=np.cross([0,0,1],view);X/=np.linalg.norm(X);Y=np.cross(view,X)
 B=np.array([X,Y,view]);a=p@B.T;tri=a[f]
 v=np.cross(tri[:,1,:]-tri[:,0,:],tri[:,2,:]-tri[:,0,:]);v=v/np.linalg.norm(v,axis=1)[:,None]
 depth=tri[:,:,2].mean(1);idx=np.argsort(depth)
 val=d['mov'][f].mean(1)*1000
 col=scheme(norm(val));col[:,:3]*=(.50+.50*np.abs(v@np.array([-.36,.49,.79])))[:,None]
 poly=PolyCollection(tri[idx,:,:2],facecolors=col[idx],linewidths=.18,edgecolors=(.025,.11,.19,.42),antialiased=True)
 ax.add_collection(poly);bound=a[:,:2];center=(bound.min(0)+bound.max(0))*.5
 ax.set_xlim(center[0]-31,center[0]+31);ax.set_ylim(center[1]-15,center[1]+15)
 text(left+.22,.266,['Fixed at the top   •   Spring pulls down','Fixed at the back   •   Spring pulls up'][i],10,'#385567',False,'center')
ax=fig.add_axes([.235,.160,.53,.023]);cb=fig.colorbar(mpl.cm.ScalarMappable(norm=norm,cmap=scheme),cax=ax,orientation='horizontal',ticks=np.arange(0,vmax+.1,.5))
cb.ax.tick_params(labelsize=9,colors=ink,length=3);cb.outline.set_visible(False)
text(.21,.172,'Fixed',10,ink,True,'right');text(.785,.172,'Movement (µm)',10,ink,True)
text(.5,.061,'Mesh shown on undeformed geometry. Assumed stiffness 1.5 GPa. Printed material and screw joints require testing.',10,ink,False,'center')
fig.savefig(out/'Mounts.png',dpi=165);fig.savefig('review.png',dpi=79)
