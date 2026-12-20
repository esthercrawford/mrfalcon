import moderngl as gl,numpy as np,trimesh as tr,json,os,sys,time,math
from math import pi,cos,sin,radians as rad
from PIL import Image,ImageDraw,ImageFont
W,H=1600,900
ctx=gl.create_standalone_context(require=330)
ctx.gc_mode='auto'
p=ctx.program(vertex_shader="""#version 330
uniform sampler2D matrices;
uniform mat3 cam;
uniform vec3 focus;
uniform float span;
in vec3 point,nor,col;in float id;
out vec3 N,C,view,local;out float kind;
void main(){
 int i=int(id);
 mat4 m=mat4(texelFetch(matrices,ivec2(0,i),0),texelFetch(matrices,ivec2(1,i),0),texelFetch(matrices,ivec2(2,i),0),texelFetch(matrices,ivec2(3,i),0));
 vec4 opt=texelFetch(matrices,ivec2(4,i),0);
 vec3 pos=(m*vec4(point,1)).xyz;
 local=point;N=cam*mat3(m)*nor;C=col*opt.xyz;kind=opt.w;
 view=cam*(pos-focus);
 gl_Position=vec4(.355+view.x*1.125/span,view.y*2./span,-view.z/1700.,1.);
}""",fragment_shader="""#version 330
uniform sampler2D label;in vec3 C,N,view,local;in float kind;out vec4 frag;
uniform float power;
void main(){
 vec3 n=normalize(N);if(kind<0.)n=normalize(cross(dFdx(view),dFdy(view)));
 if(n.z<0.)n=-n;
 vec3 light=normalize(vec3(-.55,.85,.8));float k=max(0.,dot(n,light));
 float spec=pow(max(0.,dot(n,normalize(light+vec3(0,0,1)))),kind>0.5?55.:25.);
 float fres=pow(1.-max(0.,n.z),3.);
 vec3 rgb=C*(.68+.32*k+.07*n.y)+vec3(.125,.145,.17)*fres+spec*(kind>.5?.44:.05);
 if(kind< -1.5){
 vec2 r=kind< -3.5?vec2(local.y+35.,local.z-185.):local.xy;
 if(int(-kind)==3||int(-kind)==5)r-=kind< -3.5?vec2(37.83678,0.):vec2(0.,37.83678);
 float m=int(-kind)==3||int(-kind)==5?7.:19.;
 if(abs(r.x)<.8 && r.y>.60*m && r.y<m)rgb=vec3(.38,.21,.13);
 }
 if(kind>2.5){
 vec2 v=vec2(.5+local.x/28.,.5-(local.z-86.)/28.);
 rgb=mix(rgb,vec3(1.,.925,.76),texture(label,v).r);
 }
 if(kind>1.5&&kind<2.5)rgb=mix(vec3(.65,.61,.55),vec3(1.,.96,.73),power);
 frag=vec4(rgb,1.);
}""")
q=ctx.program(vertex_shader="""#version 330
out vec2 uv;
void main(){uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(uv*2.-1.,0,1);}""",fragment_shader="""#version 330
in vec2 uv;out vec4 frag;
uniform sampler2D scene,depth,hud;
uniform vec4 settings,ground;uniform vec2 light;
void main(){
vec2 r=vec2(1.77778,1);vec2 st=(uv-vec2(.68,.5))*r;
float t=settings.x,f=settings.y,power=settings.z,show=settings.w;
vec3 rgb=vec3(.978,.97,.948)-vec3(.092,.119,.14)*exp(-dot(st,st)*3.);
vec2 g=(uv-ground.xy)/ground.zw;
rgb*=1.-show*(.14*exp(-dot(g,g))+.1*exp(-dot(g*2.,g*2.)));
vec2 beam=(uv-light)*vec2(8.,20.);
rgb+=vec3(.19,.107,.024)*power*exp(-dot(beam,beam));
float z=texture(depth,uv).x;
if(z<.99999){
 vec3 ob=texture(scene,uv).rgb;
 float ao=0.;float rim=0.;
 for(int i=0;i<12;i++){
 float a=float(i)*2.399963;float d=(float(i)+1.)*.00165;
 vec2 o=vec2(cos(a),sin(a))*d/r;
 float u=texture(depth,uv+o).x;float v=texture(depth,uv-o).x;
 float b=(z-u)*3400./f,c=(z-v)*3400./f;
 ao+=smoothstep(.0001,.6*d,b)* (1.-smoothstep(.015,.085,b))*(1.-smoothstep(.05,.65,-c/d));
 }
 rgb=ob*(1.-.042*ao);
}
vec4 el=texture(hud,vec2(uv.x,1.-uv.y));
rgb=mix(rgb,el.rgb,el.a);
if(uv.y<.005)rgb=uv.x<t?vec3(.51,.21,.28):vec3(.85,.83,.79);
frag=vec4(rgb,1.);
}""")
models=json.load(open('../../outputs/Falcon-E/source/model.json'))
offset=json.load(open('../offsets.json'))
names=[];vs=[];fs=[];base=0
for i,(n,c,g,k,v,faces) in enumerate(models):
 m=tr.Trimesh(v,faces,process=False)
 if k=='core' and max(c)<.21:c=[.235,.31,.39]
 if 'belt' in n:c=[.095,.1,.13]
 if 'motor' in n:c=[.15,.185,.23]
 if '60T' in n or '20T' in n:c=[.97,.65,.23]
 if 'Controller' in n or 'Display' in n:c=[.15,.59,.51]
 names.append((n,g,k))
 vs.append(np.hstack((m.vertices,m.vertex_normals,np.tile(c+[i],(len(v),1)))))
 fs.append(m.faces+base);base+=len(v)
buf=ctx.buffer(np.vstack(vs).astype('f4').tobytes());idx=ctx.buffer(np.vstack(fs).astype('i4').tobytes())
vao=ctx.vertex_array(p,[(buf,'3f 3f 3f 1f','point','nor','col','id')],idx)
quad=ctx.vertex_array(q,[])
mt=ctx.texture((5,len(models)),4,dtype='f4')
p['matrices']=0
tex=ctx.texture((W,H),4);dep=ctx.depth_texture((W,H));dep.compare_func='';dep.filter=gl.NEAREST,gl.NEAREST
target=ctx.framebuffer([tex],dep); final=ctx.simple_framebuffer((W,H),components=4)
hud=ctx.texture((W,H),4)
for j,key in enumerate(['scene','depth','hud']):q[key]=j
tag=Image.new('L',(256,256));tagdraw=ImageDraw.Draw(tag)
tagdraw.multiline_text((128,128),'Mr\nFalcon',font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',51),anchor='mm',spacing=1,align='center',fill=255)
tx=ctx.texture((256,256),1,tag.tobytes());tx.build_mipmaps();p['label']=4
def draw(mats,a,e,focus,span,show,power,frac):
 ca,sa,ce,se=cos(a),sin(a),cos(e),sin(e)
 cam=np.array([[ca,-sa,0],[sa*se,ca*se,ce],[-sa*ce,-ca*ce,se]])
 pos=cam@(-np.array(focus))
 def pt(pos):return (.6775+pos[0]*.5625/span,.5+pos[1]/span)
 target.use();target.clear(0,0,0,0,depth=1);ctx.enable(gl.DEPTH_TEST)
 p['cam'].write(cam.T.astype('f4').tobytes());p['focus']=focus;p['span']=span;p['power']=power
 mt.write(mats.tobytes());mt.use(0);tx.use(4);vao.render()
 ctx.disable(gl.DEPTH_TEST);final.use()
 tex.use(0);dep.use(1);hud.use(2)
 q['settings']=(frac,span,power,show)
 q['ground']=(*pt(pos),60/span,24/span);q['light']=pt(cam@np.array([0,-146,0])+pos)
 quad.render(vertices=3)
 return final.read(components=4,alignment=1)
