from math import *
import numpy as np
def levels(pitch=-8,tilt=42,beam=55,lumen=60,trans=.73,width=148,depth=210):
 t=radians(pitch);f=35+52.05*cos(t)-59*sin(t); h=185-52.05*sin(t)-59*cos(t)
 a=radians(tilt-pitch);n=log(.5)/log(cos(radians(beam/2)))
 x,z=np.meshgrid(np.linspace(0,width/2,8),np.linspace(140,140+depth,21)); d=np.sqrt(h*h+(z-f)**2+x*x)
 c=(h*cos(a)+(z-f)*sin(a))/d
 lx=lumen*trans*(n+1)/(2*pi)*np.maximum(0,c)**n*h/d**3*1e6
 req=max(300/lx[10,0],150/lx[0,-1],150/lx[-1,-1])
 return np.array([req*lumen,lx[10,0],lx[0,-1],lx[-1,-1],lx.max(),lx.min(),lx.mean()])
for beam in (46,50,55,60,70,80,90,105,120):
 sm=min((levels(tilt=i,beam=beam)[0],i) for i in range(25,65))
 z=levels(tilt=sm[1],beam=beam)
 print(beam,sm[1],z.round(),round(z[4]*z[0]/60))
for p in [-10,-8,-6,-4,0,12]:
 print(p,levels(pitch=p,tilt=44,beam=60,lumen=70).round())
