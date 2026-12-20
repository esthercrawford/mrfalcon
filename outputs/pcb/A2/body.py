from layout import *
for r,(x,y,a,b,h) in boxes.items():
 for t,(X,Y,A,B,H) in boxes.items():
  if r<t and min(a-X,A-x,b-Y,B-y)>-.22:print(r,t)
