// Revision I optical geometry, projected onto a horizontal work surface. Distances in mm.
'use strict';
const FalconLight = (() => {
  const radians = d => d * Math.PI / 180;
  const cases = {
    near:{pitch:12, yaw:0, aim:34, beam:120, flux:24, transmission:73, near:140, height:0},
    neutral:{pitch:0, yaw:0, aim:34, beam:120, flux:24, transmission:73, near:140, height:0},
    strip:{pitch:-8, yaw:0, aim:34, beam:120, flux:24, transmission:73, near:140, height:0},
    cartridge:{pitch:-3,yaw:0,aim:52,beam:60,flux:60,transmission:73,near:140,height:0,cartridge:true},
    target:{pitch:-8, yaw:0, aim:52, beam:60, flux:60, transmission:73, near:140, height:0}
  };
  const bounds = {pitch:[-10,12],yaw:[-15,15],aim:[15,65],beam:[15,150],flux:[0,500],transmission:[1,100],near:[100,400],height:[0,40]};
  function valid(data,ranges){
    return Object.entries(ranges).every(([k,[lo,hi]])=> Number.isFinite(data[k]) && data[k]>=lo && data[k]<=hi);
  }
  function optics(data) {
    if(!valid(data,bounds))throw new Error('Check page and light inputs.');
    const {pitch,yaw,aim,beam,flux,transmission,near,height}=data;
    const t = radians(pitch), y = radians(yaw), a = radians(aim-pitch);
    const reach=data.cartridge?53.95:52.05,drop=data.cartridge?60.5:59;
    const f = 35+reach*Math.cos(t)-drop*Math.sin(t);
    const h = 185-reach*Math.sin(t)-drop*Math.cos(t)-height;
    const n = Math.log(.5) / Math.log(Math.cos(radians(beam/2)));
    const axis = f+h*Math.tan(a);
    function perLumen(x,d) {
      const forward=x*Math.sin(y)+d*Math.cos(y)-f;
      const side=x*Math.cos(y)-d*Math.sin(y);
      const r=Math.hypot(forward,side,h);
      const ct=Math.max(0,(forward*Math.sin(a)+h*Math.cos(a))/r);
      return 1e6 * transmission/100 * (n+1)/(2*Math.PI) * ct**n * h/(r**3);
    }
    const points=[[0,near+105],[-74,near],[74,near],[-74,near+210],[74,near+210]];
    const ratios=points.map(([x,d])=>perLumen(x,d));
    const required=Math.max(...ratios.map((v,i)=>v>0?(i===0?300:150)/v:Infinity));
    const lux=ratios.map(v=>v*flux);
    const at=(x,d)=>perLumen(x,d)*flux;
    return {at,h,f,lux,n,required,hitX:axis*Math.sin(y),hitF:axis*Math.cos(y),meets:flux>=required};
  }
  // Inputs are draft allocations at each load's specified upstream bus.
  const base={board:180,boardP:500,eyes:160,eyesP:240,lamp:50,lampP:50,extra:30,extraP:60,
              yaw:250,yawP:450,pitch:250,pitchP:450,wall:3000,vm:9,source9:3000,eta:88,reserve:20};
  const ranges=Object.fromEntries(Object.keys(base).map(k=>[k,[0,5000]]));
  Object.assign(ranges,{wall:[1,5000],vm:[6,15],source9:[1,5000],eta:[50,100],reserve:[0,50]});
  function power(data) {
    if(!valid(data,ranges))throw new Error('Check the power inputs.');
    const optics=['board','eyes','lamp','extra'], motion=['yaw','pitch'];
    if([...optics,...motion].some(k=>data[k]>data[k+'P']))throw new Error('Check peaks. Each must be at least the sustained current.');
    const sum=(a,p)=>a.reduce((v,k)=>v+data[k+p],0)/1000;
    const calc=p=>{
      const lampBus=sum(optics,p),motors=sum(motion,p);
      const combined=lampBus*5/(data.eta/100)/data.vm+motors;
      return {lampBus,motors,combined,watts:combined*data.vm};
    };
    const margin=1-data.reserve/100;
    const sustained=calc(''),peak=calc('P');
    return {sustained,peak,wallAvailable:data.wall/1000*margin,sourceAvailable:data.source9/1000*margin};
  }
  return {optics,power,base,cases,bounds,ranges};
})();
if(typeof module!=='undefined')module.exports=FalconLight;
