import json
from pathlib import Path
B={};clear=[]
def put(n,*v): B[n]=v
put('board',39.6,-4,9.75,1.6,57,54)
put('power',-25,63,20,50,1.6,38)
for b in ['control','power']:
 for r,(x,y,X,Y,h) in json.load(open(b+'/bodies.json')).items():
  if b=='power':put('B'+r,x-25,64.6,20+y,X-x,h,Y-y)
  else:put('A'+r,41.2,y-4,x+9.75,h,Y-y,X-x)
put('ESP',49.71,-13,8.75,6,69,30)
for i in range(2):put(['pitch','yaw'][i],49.71,2.45+28*i,39.25,6,21.5,18.8)
put('microphone',-54.6,15,30,13,18,18)
put('amplifier',-55.6,-5,20,14,18,22)
put('speaker',-14,-47,43,28,10,28)
put('LDD',-54,14,13,10,24,10)
put('M1 turn',55.2,7.3,58.75,4,10,5)
put('M2 turn',55.2,32.2,58.75,3.2,10,5)
put('feed turn',55.2,19.5,58.75,4,12,5)
put('power exit',8,78.6,21.5,9,4,5)
