from pathlib import Path
s=Path('outputs/Falcon-E/source/core.py').read_text()
out=open('work/falcon.fs','w')
def emit(x):print(x,file=out)
emit('''FeatureScript 3149;
import(path : "onshape/std/common.fs", version : "3149.0");
function boxF(context is Context,id is Id,p is Vector,w is Vector,r is number,ax is Vector) returns Query {
 fCuboid(context,id+"raw",{"corner1":(p-w/2)*millimeter,"corner2":(p+w/2)*millimeter});
 const q=qCreatedBy(id+"raw",EntityType.BODY);
 if(r>0) opFillet(context,id+"round",{"entities":qParallelEdges(qOwnedByBody(q,EntityType.EDGE),ax),"radius":r*millimeter});
 return q;
}
function rod(context is Context,id is Id,p is Vector,d is number,h is number,a is Vector) returns Query {
 fCylinder(context,id,{"bottomCenter":(p-a*h/2)*millimeter,"topCenter":(p+a*h/2)*millimeter,"radius":d/2*millimeter});
 return qCreatedBy(id,EntityType.BODY);
}
function subF(context is Context,id is Id,q is Query,arr is array) returns Query {
 opBoolean(context,id,{"targets":q,"tools":qUnion(arr),"operationType":BooleanOperationType.SUBTRACTION});
 return q;
}
function joinF(context is Context,id is Id,arr is array) returns Query {
 opBoolean(context,id,{"tools":qUnion(arr),"operationType":BooleanOperationType.UNION});
 return arr[0];
}
function moveF(context is Context,id is Id,q is Query,t is Transform) returns Query {
 opTransform(context,id,{"bodies":q,"transform":t});
 return q;
}
annotation { "Feature Type Name" : "FalconDrive" }
export const falconDrive = defineFeature(function(context is Context,id is Id,definition is map)
precondition {
 annotation {"Name":"625 pocket diameter"}
 isLength(definition.seat,{(millimeter):[15.9,16.2,16.5]} as LengthBoundSpec);
 annotation {"Name":"Split clamp bore"}
 isLength(definition.grip,{(millimeter):[4.9,5.05,5.2]} as LengthBoundSpec);
 annotation {"Name":"M3 pilot diameter"}
 isLength(definition.pilot,{(millimeter):[2.4,2.6,2.8]} as LengthBoundSpec);
}
{
 const seat=definition.seat/millimeter;
 const grip=definition.grip/millimeter;
 const pilot=definition.pilot/millimeter;''')
import math,itertools,numpy as np
from math import sin,cos,radians,pi
exec(s[s.index('C=37'):s.index('def b(')])
num=0
def val(x):return str(round(float(x),8))
def vec(a):return 'vector('+','.join(map(val,a))+')'
def op(fn,*args):
 global num
 num+=1
 v='v'+str(num)
 emit(' const '+v+'='+fn+'(context,id+"'+v+'",'+','.join(map(str,args))+');')
 return v
def b(x,y,z,w,d,h,f=0,axis='Z'):return op('boxF',vec([x,y,z]),vec([w,d,h]),f,vec(globals()[axis]))
def c(x,y,z,d,l,a=Z):return op('rod',vec([x,y,z]),{16.2:'seat',5.05:'grip',2.6:'pilot'}.get(d,d),l,vec(a))
def union(*a):return op('joinF','['+','.join(a)+']')
def cut(a,*tools):return op('subF',a,'['+','.join(tools)+']')
def turn(a,axis,t,pt=(0,0,0)):return op('moveF',a,'rotationAround(line('+vec(pt)+'*millimeter,'+vec(axis)+'),'+val(t)+'*degree)')
def to(a,x,y,z):return op('moveF',a,'transform('+vec([x,y,z])+'*millimeter)')
count=0
def add(n,a,col='ink',g=0,ori='Z'):
 global count
 count+=1
 rgb={'ink':(.22,.28,.37) if not n.startswith('REF') else (.12,.14,.18),'metal':(.66,.72,.78),'brass':(.94,.6,.2)}[col]
 emit(' if(evaluateQueryCount(context,'+a+')!=1) throw regenError("Check '+n+'");')
 emit(' setProperty(context,{"entities":'+a+',"propertyType":PropertyType.NAME,"value":"'+n+'"});')
 emit(' setProperty(context,{"entities":'+a+',"propertyType":PropertyType.APPEARANCE,"value":color'+str(rgb)+'});')
s=s[s.index('def ref('):s.index('# board packages')]
s=s.replace('cq.Workplane().center(i*7.75,C+j*7.75).slot2D(4.5,2.5,90).extrude(10).translate((0,0,40)).val()', 'union(b(i*7.75,C+j*7.75,45,2.5,2,10),*[c(i*7.75,C+j*7.75+k,45,2.5,10) for k in S])')
s=s.replace('c(x,y,67,7,20)','c(x,y,65.5,7,23)').replace('else 57','else 54')
s=s.replace(" ref('P_belt'",s[s.index(' path=to'):s.index(" ref('Y_belt'")]+" ref('P_belt'")
s=s.replace("turn(to(a,0,0,-42),Y,90).translate((25,-35,P))","to(turn(to(a,0,0,-42),Y,90),25,-35,P)")
exec(s)
emit(''' const parts=qBodyType(qCreatedBy(id,EntityType.BODY),BodyType.SOLID);
 println(evaluateQueryCount(context,parts));
 println(evVolume(context,{"entities":parts})/millimeter^3);
 if(evaluateQueryCount(context,parts)!='''+str(count)+''') throw regenError("Unexpected drive solid count");
}, {"seat":16.2*millimeter,"grip":5.05*millimeter,"pilot":2.6*millimeter});''')
print(count)
