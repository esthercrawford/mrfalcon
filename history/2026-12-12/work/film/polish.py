p='gpu.py'
s=open(p).read().replace('out vec3 N,C,view;', 'out vec3 N,C,view,local;').replace('in vec3 C,N,view;', 'uniform sampler2D label;in vec3 C,N,view,local;').replace('N=cam*','local=point;N=cam*').replace('if(kind>1.5)rgb=', '''if(kind< -1.5){
 vec2 r=kind< -3.5?vec2(local.y+35.,local.z-185.):local.xy;
 if(int(-kind)==3||int(-kind)==5)r-=kind< -3.5?vec2(37.83678,0.):vec2(0.,37.83678);
 float m=int(-kind)==3||int(-kind)==5?7.:19.;
 if(abs(r.x)<.8 && r.y>.60*m && r.y<m)rgb=vec3(.38,.21,.13);
 }
 if(kind>2.5){
 vec2 v=vec2(.5+local.x/28.,.5-(local.z-86.)/28.);
 rgb=mix(rgb,vec3(1.,.925,.76),texture(label,v).r);
 }
 if(kind>1.5&&kind<2.5)rgb=''')
s=s.replace('def draw(mats', '''tag=Image.new('L',(256,256));tagdraw=ImageDraw.Draw(tag)
tagdraw.multiline_text((128,128),'Mr\\nFalcon',font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',51),anchor='mm',spacing=1,align='center',fill=255)
tx=ctx.texture((256,256),1,tag.tobytes());tx.build_mipmaps();p['label']=4
def draw(mats''').replace('mt.use(0);','mt.use(0);tx.use(4);')
open(p,'w').write(s)
p='movie.py'
s=open(p).read().replace('last=None','markers={"REF_Y_60T":-2,"REF_Y_20T":-3,"REF_P_60T":-4,"REF_P_20T":-5,"Tag":3}\nlast=None').replace(' return draw(mats','  if n in markers:mats[j,4,3]=markers[n]\n return draw(mats').replace('e=.04+.1*E()','e=-.17+.12*E()').replace('on=u>.52;y=-42*(1-E(.52,.76))','on=u>.47;y=-58*(1-E(.47,.66));z=-130*(1-E(.47,.61))').replace('span=451-112*E(.24,.96)','span=620-281*E(.33,.96)').replace('x,y,z=d*t','x,y,z=(d+np.array([0,0,134]))*t*.58').replace('span=344+14*E()','span=344+14*E()+145*sin(pi*E(.02,.46))')
open(p,'w').write(s)
