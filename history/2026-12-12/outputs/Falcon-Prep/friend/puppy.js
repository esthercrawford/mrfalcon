import * as T from "three";
// Expressive desktop character. Coordinates are artistic, not printable dimensions.
export function puppy(canvas){
 const renderer=new T.WebGLRenderer({canvas,alpha:true,antialias:true,powerPreference:'low-power'});
 renderer.setPixelRatio(Math.min(2,window.devicePixelRatio||1));
 renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFSoftShadowMap;
 const scene=new T.Scene(),cam=new T.OrthographicCamera(-3,3,3,-3,.1,60);
 const group=(p,x=0,y=0,z=0)=>{let g=new T.Group;p.add(g);g.position.set(x,y,z);return g};
 const mat=(color,roughness=.76)=>new T.MeshStandardMaterial({color,roughness});
 const cream=mat(0xf6e6ce),pale=mat(0xfff2dc),warm=mat(0xe3c9ab),nose=mat(0x281b1c,.37),ear=mat(0xaf8774),blue=mat(0x4d6785),red=mat(0x872f41),dark=mat(0x392423),line=mat(0xb48464),gold=mat(0xe4b071),eye=mat(0x140d10,.22);
 const spec=new T.MeshBasicMaterial({color:0xfffcf6});
 const unit=new T.SphereGeometry(1,56,36);
 function mesh(p,g,m,x=0,y=0,z=0){const a=new T.Mesh(g,m);a.position.set(x,y,z);a.castShadow=a.receiveShadow=true;p.add(a);return a}
 function oval(p,m,x,y,z,a,b,c,rz=0){const o=mesh(p,unit,m,x,y,z);o.scale.set(a,b,c);o.rotation.z=rz;return o}
 const v=arr=>new T.Vector3(...arr);
 function curve(p,m,coords,r,ends=true){
  let tube=mesh(p,new T.TubeGeometry(new T.CatmullRomCurve3(coords.map(v)),24,r,9,false),m);
  if(ends)for(const a of [coords[0],coords.at(-1)])oval(p,m,...a,r,r,r);
  return tube;
 }
 // A swept oval loft gives each ear, brow and tuft its own changing cross section.
 function loft(p,m,points,axis=[0,0,1]){
  const path=new T.CatmullRomCurve3(points.map(a=>v(a.slice(0,3)))),n=44,k=32,P=[],I=[];
  let radii=new T.CatmullRomCurve3(points.map((a,j)=>v([a[3],a[4],j])));
  for(let j=0;j<=n;j++){
   let t=j/n,C=path.getPoint(t),tangent=path.getTangent(t),X=v(axis).cross(tangent).normalize(),Z=tangent.clone().cross(X).normalize(),R=radii.getPoint(t);
   for(let i=0;i<k;i++){
    const r=i*2*Math.PI/k,V=C.clone().addScaledVector(X,R.x*Math.cos(r)).addScaledVector(Z,R.y*Math.sin(r));
    P.push(...V.toArray());let a=j*k+i,b=j*k+(i+1)%k;
    if(j<n)I.push(a,b,a+k,b,b+k,a+k);
   }
  }
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setIndex(I);g.computeVertexNormals();return mesh(p,g,m)
 }
 function roundBody(p,m,rows,z){
  const c=new T.SplineCurve(rows.map(([r,y])=>new T.Vector2(r,y)));
  return mesh(p,new T.LatheGeometry(c.getPoints(64),88),m,0,0,z)
 }
 const root=group(scene),body=group(root),tail=group(body,-.79,.59,-.68);
 let torso=roundBody(body,cream,[[0,.09],[.7,.10],[.94,.29],[1.01,.72],[.94,1.11],[.79,1.49],[.67,1.73],[.6,1.99],[0,2.03]],-.1);
 torso.scale.z=1.04;
 loft(tail,pale,[[.2,-.3,.01,.04,.04],[-.26,-.06,0,.18,.17],[-.48,.35,0,.19,.16],[-.5,.66,0,.13,.13],[-.42,.81,0,0,0]]);
 for(const s of [-1,1]){
  oval(body,cream,s*.91,.57,-.16,.53,.63,.7,-s*.16);
  oval(body,pale,s*1.04,.252,.35,.379,.265,.47);
  oval(body,cream,s*.596,.78,.55,.31,.80,.335,-s*.12);
  oval(body,pale,s*.545,.269,.886,.439,.308,.457);
  for(const off of [-.12,.12]){
   const x=.545*s+off;
   curve(body,warm,[[x,.46,1.224],[x,.40,1.27],[x,.31,1.319],[x,.2,1.31],[x,.12,1.265]],.011)
  }
 }
 let collar=roundBody(body,blue,[[0,1.584],[.72,1.584],[.77,1.62],[.746,1.73],[.702,1.825],[.64,1.84],[0,1.84]],.025);collar.scale.z=1.05;
 oval(body,cream,0,1.98,.03,.628,.49,.616);
 const tag=group(body,0,1.52,.875);tag.rotation.x=-.32;
 oval(tag,red,0,0,0,.222,.222,.051);
 const label=document.createElement('canvas');label.width=label.height=256;
 const pen=label.getContext('2d');pen.fillStyle='#ffeacd';pen.textAlign='center';pen.font='600 57px sans-serif';pen.fillText('Mr',128,113);pen.font='600 52px sans-serif';pen.fillText('Falcon',128,170);
 const tex=new T.CanvasTexture(label);tex.colorSpace=T.SRGBColorSpace;
 let text=mesh(tag,new T.PlaneGeometry(.446,.446),new T.MeshBasicMaterial({map:tex,transparent:true,depthWrite:false}),0,0,.053);text.castShadow=false;
 for(let j=0;j<3;j++)for(let i=0;i<7-j;i++){
  const x=(i-(6-j)*.5)*.088,y=1.145-.075*j,z=-.10+1.04*Math.sqrt((.93+j*.022)**2-x*x);
  oval(body,line,x,y,z,.020,.02,.023);
 }
 const neck=group(root,0,1.94,.06),head=group(neck,0,.94,.03);
 oval(head,cream,0,0,0,1.259,1.09,1.027);
 oval(head,cream,0,-.335,.14,1.196,.758,1.008);
 const eyes=[],ears=[],brows=[];
 for(const s of [-1,1]){
  let e=group(head,s*.91,.6,-.04);ears.push([e,s]);
  loft(e,ear,[[0,.052,0,.042,.04],[.135*s,-.011,0,.165,.145],[.35*s,-.29,.045,.228,.206],[.538*s,-.64,.132,.338,.246],[.565*s,-.855,.177,.353,.25],[.522*s,-1.07,.21,.275,.185],[.49*s,-1.18,.216,.125,.094],[.48*s,-1.206,.22,0,0]]);
  let g=group(head,s*.49,.046,.935);g.rotation.y=s*.31;
  let lid=group(g);eyes.push([lid,s,g]);
  oval(lid,warm,0,0,-.026,.248,.26,.097);
  oval(lid,dark,0,-.005,.018,.201,.216,.103);
  const iris=group(lid,0,0,.04);lid.userData.iris=iris;
  oval(iris,mat(0x965328,.43),0,-.01,.018,.171,.185,.092);
  iris.userData.pupil=oval(iris,eye,0,.004,.048,.137,.151,.096);
  oval(iris,spec,-.048,.071,.138,.04,.041,.014);
  oval(iris,spec,.052,-.042,.14,.014,.014,.008);
  const closed=group(g);g.userData.closed=closed;
  curve(closed,dark,[[-.159,0,.106],[0,-.048,.132],[.159,0,.106]],.022);
  let b=group(g);brows.push([b,s]);
  loft(b,pale,[[-s*.22,.31,-.004,0,0],[-s*.122,.417,-.015,.044,.057],[s*.035,.445,-.05,.058,.067],[s*.194,.382,-.092,.051,.054],[s*.297,.32,-.135,0,0]]);
 }
 // swept, asymmetrical forelock
 loft(head,pale,[[.48,.82,.36,.02,.04],[.22,1.039,.28,.13,.17],[-.09,1.197,.22,.125,.185],[-.367,1.19,.205,.079,.11],[-.518,1.13,.196,0,0]]);
 loft(head,cream,[[.306,.949,.4,.04,.04],[-.033,1.018,.43,.139,.169],[-.395,1.013,.4,.15,.17],[-.70,1.018,.32,.072,.104],[-.793,1.11,.31,0,0]]);
 loft(head,pale,[[.68,.724,.359,0,0],[.577,.943,.217,.086,.126],[.434,1.078,.149,.083,.103],[.308,1.111,.145,0,0]]);
 const muzzle=group(head,0,-.416,1.007);
 oval(muzzle,pale,0,-.07,.044,.83,.501,.455);
 oval(muzzle,pale,0,-.235,.065,.593,.37,.429);
 const mouth=oval(muzzle,dark,0,-.258,.498,.123,.024,.021);
 for(const s of [-1,1]){
  oval(muzzle,pale,s*.295,-.008,.16,.53,.392,.38);
  curve(muzzle,line,[[0,-.193,.495],[s*.1,-.228,.481],[s*.218,-.234,.469],[s*.325,-.213,.472]],.013);
  for(let j=0;j<3;j++){
   let a=[];
   for(let i=0;i<6;i++){
    let x=.42+.047*i+.014*j,y=.082-.098*j-.012*i-.0014*i*i;
    a.push([s*x,y,.16+.38*Math.sqrt(Math.max(0,1-((x-.295)/.53)**2-((y+.008)/.392)**2))]);
   }
   curve(muzzle,warm,a,.009)
  }
 }
 curve(muzzle,dark,[[0,.02,.525],[0,-.103,.514],[0,-.2,.495]],.015);
 loft(muzzle,nose,[[0,.234,.505,0,0],[0,.209,.505,.145,.093],[0,.135,.505,.208,.129],[0,.037,.515,.165,.108],[0,-.065,.51,.07,.06],[0,-.086,.51,0,0]]);
 for(let s of [-1,1])oval(muzzle,eye,s*.103,.046,.605,.023,.028,.011);
 const lightMat=new T.MeshBasicMaterial({color:0xffe2a4});
 oval(muzzle,lightMat,0,-.574,.23,.38,.061,.245);
 const beam=new T.PointLight(0xffad51,1,3.8,1.8);muzzle.add(beam);beam.position.set(0,-.68,.28);
 const key=new T.DirectionalLight(0xffebd2,2.21);key.position.set(-4,7,5);key.castShadow=true;key.shadow.mapSize.set(1024,1024);Object.assign(key.shadow.camera,{left:-4,right:4,top:6,bottom:-1,near:.5,far:18});key.shadow.normalBias=.012;key.shadow.bias=-.00025;key.shadow.radius=4;scene.add(key);
 const rim=new T.DirectionalLight(0xffd5ac,2.1);rim.position.set(4,4,-3);scene.add(rim);
 scene.add(new T.HemisphereLight(0xfffaf5,0xffdfce,1.57));
 const bounce=new T.DirectionalLight(0xf1f7ff,.65);bounce.position.set(4,1,4);scene.add(bounce);
 const shadow=mesh(scene,new T.PlaneGeometry(50,50),new T.ShadowMaterial({opacity:.105,color:0x59361e}),0,.01,0);shadow.rotation.x=-Math.PI/2;shadow.castShadow=false;
 function halo(x,z,w,h,color){
  let c=document.createElement('canvas');c.width=c.height=128;
  let ctx=c.getContext('2d'),g=ctx.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,'white');g.addColorStop(.42,'rgba(255,255,255,.51)');g.addColorStop(1,'rgba(255,255,255,0)');ctx.fillStyle=g;ctx.fillRect(0,0,128,128);
  let a=mesh(scene,new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:new T.CanvasTexture(c),transparent:true,color,depthWrite:false}),x,.021,z);a.castShadow=false;a.rotation.x=-Math.PI/2;return a
 }
 halo(0,.15,4.36,3.8,0x77503c).material.opacity=.4;
 for(let s of [-1,1])halo(s*.57,.837,1.54,1.83,0x462915).material.opacity=.46;
 const glow=halo(0,2.4,3.3,2.55,0xffcd6d);
 const radiance=new T.Sprite(new T.SpriteMaterial({map:glow.material.map,color:0xffb65c,blending:T.AdditiveBlending,depthWrite:false,transparent:true}));
 radiance.scale.set(1.65,.95,1);radiance.position.set(0,-.57,.48);muzzle.add(radiance);
 function resize(){
  const w=canvas.clientWidth,h=canvas.clientHeight;if(!w||!h)return;
  renderer.setSize(w,h,false);const zoom=Math.max(2.53,2.16*h/w);cam.top=zoom;cam.bottom=-zoom;cam.left=-zoom*w/h;cam.right=zoom*w/h;cam.updateProjectionMatrix();
 }
 new ResizeObserver(resize).observe(canvas);resize();
 cam.position.set(-3.7,4.64,12.6);cam.lookAt(0,2.04,0);
 return function render(p){
  neck.rotation.order='YXZ';neck.rotation.y=p.yaw;neck.rotation.x=p.pitch;neck.rotation.z=p.roll;
  for(let [l,s,g] of eyes){l.scale.y=Math.max(.001,1-p.close);l.visible=p.close<.88;g.userData.closed.visible=!l.visible;
   l.userData.iris.position.x=-.018*s+p.gaze;l.userData.iris.position.y=p.glance;
   let pupil=l.userData.iris.userData.pupil;
   pupil.scale.x=.137*p.dilation;pupil.scale.y=.151*p.dilation;}
  for(let [b,s] of brows){b.position.y=p.brow*(s<0?1:.6);b.rotation.z=-s*p.brow*.75}
  for(let [e,s] of ears)e.rotation.z=s*p.perk;
  tail.rotation.z=p.wag;
  mouth.scale.y=.022+p.talk*.095;
  radiance.material.opacity=.67*p.level;beam.intensity=p.level*2.6;lightMat.color.set(p.level>.02?0xffebbc:0xc6aa88);
  glow.material.opacity=p.level*.98;glow.position.x=Math.sin(p.yaw)*1.8;
  renderer.render(scene,cam);
 }
}
