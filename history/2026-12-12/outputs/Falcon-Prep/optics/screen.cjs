'use strict';
const M=require('../electrical/model.js'), c=M.cases.cartridge,assert=require('node:assert/strict');
const scans=[];
for(const tilt of [-8,-7,-6,-5,-4,-3,-2,-1,0,1,2,3,4]){
 let worst=0,weak,n=0;
 for(let yaw of [-2,0,2])for(let pitch of [tilt-1,tilt,tilt+1].filter(v=>v>=-8))for(let aim of [50,52,54])for(let near of [130,140,150])for(let beam of [55,60,65])for(let height of [0,8]){
  const test={...c,yaw,pitch,aim,near,beam,height};
  const r=M.optics(test);n++;
  if(r.required>worst){worst=r.required;weak=test}
 }
 const o=M.optics({...c,pitch:tilt});
 scans.push({tilt,n,required:worst,nominal:o.lux,weak,weakest:Math.min(...M.optics(weak).lux)});
}
const best=scans.slice().sort((a,b)=>a.required-b.required)[0];
assert.equal(best.tilt,-3);assert.equal(Math.ceil(best.required),82);
assert.equal(Math.ceil(scans[0].required),147);
const x=M.optics(c);assert(Math.abs(x.h-127.4064)<.001&&Math.abs(x.f-92.0424)<.001);
console.log('pitch,samples,lm at 73%,nominal center,nominal near,nominal far,lowest sampled corner at 60 lm');
for(let {tilt,n,required,nominal,weakest} of scans)console.log([tilt,n,...[required,nominal[0],nominal[1],nominal[3],weakest].map(v=>v.toFixed(2))].join(','));
