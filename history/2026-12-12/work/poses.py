import re,sys
s=open('work/falcon.fs').read()
parts=re.findall('entities":(v[0-9]+),"propertyType":PropertyType.NAME,"value":"([^"]+)"',s)
def group(v,n):
 if n.startswith('REF Rear') or int(v[1:])>=547 and not n.startswith('REF Tray'):return 2
 if n.startswith(('20_','21_','REF_Crown','REF_P_shaft','REF_P_left_lock','REF_P_inner_lock','REF_P_60T')):return 2
 if n.startswith(('1','REF_P_','REF_pitch','REF_yaw','REF_Cheek','REF_Motor_P','REF_Y_60','REF_Y_shaft','REF_Y_lock')):return 1 if n!='REF_yaw_limit_pin' else 0
 return 0
def query(f):return 'qUnion(['+','.join(v for v,n in parts if f(group(v,n),int(v[1:]),n))+'])'
s=s.replace('precondition {','''precondition {
 annotation {"Name":"Look sideways"}
 isAngle(definition.yaw,{(degree):[-15,0,15]} as AngleBoundSpec);
 annotation {"Name":"Nod down"}
 isAngle(definition.nod,{(degree):[-10,0,12]} as AngleBoundSpec);''').replace('{"seat":16.2','{"yaw":0*degree,"nod":0*degree,"seat":16.2')
q='const headSet='+query(lambda g,i,n:g==2)+';\nconst yokeSet='+query(lambda g,i,n:g==1)+';\n'
q+='const fixedSkin='+query(lambda g,i,n:g==0 and i>400 and not n.startswith('REF'))+';\nconst headSkin='+query(lambda g,i,n:g==2 and i>400)+';\n'
q+='''const pivot=line(vector(0,-35,185)*millimeter,vector(1,0,0));
 const turn=line(vector(0,0,0)*millimeter,vector(0,0,1));
'''
if 'check' in sys.argv:
 q+='''var last=identityTransform();
 var lastYaw=identityTransform();
 for(var a in [[0,0],[12,15],[-10,-15],[12,-15],[-10,15],[12,0],[-10,0]]) {
 const y=rotationAround(turn,a[1]*degree);
 const t=y*rotationAround(pivot,a[0]*degree);
 const j=id+("trial"~a[0]~"p"~a[1]);
 if(a[0]!=0) {
 opTransform(context,j+"h",{"bodies":headSet,"transform":t*inverse(last)});
 if(y!=lastYaw) opTransform(context,j+"y",{"bodies":yokeSet,"transform":y*inverse(lastYaw)});
 }
 last=t; lastYaw=y;
 println([a,evDistance(context,{"side0":headSkin,"side1":fixedSkin}).distance/millimeter,evDistance(context,{"side0":headSkin,"side1":yokeSet}).distance/millimeter,evDistance(context,{"side0":yokeSet,"side1":fixedSkin}).distance/millimeter]);
 }
'''.replace('id+("trial"~a[0]~"p"~a[1])','id+("trial"~(20+a[0])~"p"~(20+a[1]))')
else:
 q+='''if(definition.nod!=0*degree) opTransform(context,id+"nod",{"bodies":headSet,"transform":rotationAround(pivot,definition.nod)});
 if(definition.yaw!=0*degree) opTransform(context,id+"yaw",{"bodies":qUnion([headSet,yokeSet]),"transform":rotationAround(turn,definition.yaw)});
 println(evDistance(context,{"side0":headSkin,"side1":fixedSkin}).distance/millimeter);
'''
open('work/falcon.fs','w').write(s.replace('const parts=',q+'const parts='))
