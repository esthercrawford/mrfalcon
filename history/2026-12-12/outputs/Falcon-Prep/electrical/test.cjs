'use strict';
const m=require('./model.js'), a=require('node:assert/strict');
const near=(x,y,eps=1e-5)=>a(Math.abs(x-y)<eps,x+' / '+y);
let r=m.optics(m.cases.neutral);
near(r.h,126);near(r.f,87.05);near(r.hitX,0);near(r.hitF,172.03807);near(r.n,1);
near(r.lux[0],81.28,.01);near(r.lux[3],21.58,.01);a(!r.meets);
r=m.optics(m.cases.target);a(r.meets);near(r.lux[0],602,.5);near(r.lux[4],176,.5);
a(m.optics(m.cases.near).lux[0]<m.optics(m.cases.strip).lux[0]);
for(const b of Object.values(m.cases)){
 const mirror=yaw=>m.optics({...b,yaw}).lux;
 near(mirror(-12)[1],mirror(12)[2]);near(mirror(11)[4],mirror(-11)[3]);
 const dbl=m.optics({...b,flux:2*b.flux});
 near(dbl.lux[0],2*m.optics(b).lux[0]);
}
for(let pitch=-10;pitch<=12;pitch++)for(let yaw=-15;yaw<=15;yaw++){
 const v=m.optics({...m.cases.strip,pitch,yaw});
 a(v.lux.every(x=>x>=0&&Number.isFinite(x)));
}
a.throws(()=>m.optics({...m.cases.neutral,pitch:18}));
const q=m.power(m.base);
near(q.peak.lampBus,.85);near(q.sustained.lampBus,.42);near(q.peak.motors,.9);
near(q.peak.watts,8.1+4.25/.88);near(q.wallAvailable,2.4);
a.throws(()=>m.power({...m.base,eyesP:1}));a.throws(()=>m.power({...m.base,eta:0}));
for(const [k,v] of Object.entries(m.cases)){let x=m.optics(v);console.log(k, x.lux.map(a=>a.toFixed(1)),x.required.toFixed(2),x.hitF.toFixed(1));}
console.log(q,'Model checks passed');
