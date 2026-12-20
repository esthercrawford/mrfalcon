'use strict';
const el=id=>document.getElementById(id);
const M=FalconLight;
function put(group,id,label,range,access){
  const host=document.createElement('label');
  host.textContent=label;
  const x=document.createElement('input');
  x.setAttribute('aria-label',access||label);x.type='number';x.id=group+'-'+id;x.required=true;
  [x.min,x.max]=range;x.step='any';x.title=range.join(' to ');host.appendChild(x);el(group).appendChild(host);
}
const display=(name,msg,ok)=>{
  el(name).textContent=msg;el(name).className=ok===undefined?'':ok?'good':'bad';
};
const captions={pitch:'Head pitch · °',yaw:'Yaw · °',aim:'Aim from down · °',beam:'Full beam width · °',flux:'Source · lm',transmission:'Throughput · %',near:'Near edge · mm',height:'Page height · mm'};
for(const [id,label] of Object.entries(captions))put('light',id,label,M.bounds[id]);
const buttons=[...document.querySelectorAll('button[data-k]')];
const colors=[[38,49,85],[60,124,142],[228,188,113],[255,246,191]];
function color(l){
  const i=l<150?0:l<300?1:2;
  const f=Math.min(1,(l-i*150)/(i===2?300:150));
  return colors[i].map((v,k)=>v*(1-f)+colors[i+1][k]*f);
}
const ctx=el('map').getContext('2d');
let activeCase;
function paint(k){
  if(k)activeCase=k;
  buttons.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.k===activeCase)));
  const input={cartridge:activeCase==="cartridge"};
  for(const key of Object.keys(captions)){
    const p=el('light-'+key);
    if(k)p.value=M.cases[k][key];
    input[key]=p.valueAsNumber;
  }
  let o;
  try{o=M.optics(input)}
  catch(e){
    display('result',e.message,false);el('axis').textContent='';
    ctx.clearRect(0,0,148,210);
    for(let i=0;i<5;i++)el('v'+i).textContent='–';
    return;
  }
  let peak=0;
  const bitmap=ctx.createImageData(148,210);
  for(let row=0;row<210;row++)for(let col=0;col<148;col++){
    const l=o.at(col-73.5,input.near+209.5-row);peak=Math.max(peak,l);
    const rgb=color(l),p=4*(row*148+col);
    bitmap.data[p]=rgb[0];bitmap.data[p+1]=rgb[1];bitmap.data[p+2]=rgb[2];bitmap.data[p+3]=255;
  }
  ctx.putImageData(bitmap,0,0);
  o.lux.forEach((v,i)=>el('v'+i).textContent=v.toFixed(1));
  const target=Number.isFinite(o.required)&&o.required<1e5?Math.ceil(o.required)+' lm minimum at this geometry.':'Re-aim the beam.';
  display('result',(o.meets?'Meets all five modeled targets. ':'Below target. ')+target+' Peak ≈ '+Math.round(peak)+' lux.',o.meets);
  el('axis').textContent=(input.cartridge?'Trial cartridge · ':'Original seat · ')+'Axis on page plane ≈ '+Math.round(o.hitF)+' mm ahead of pivot, '+Math.round(o.hitX)+' mm across.';
}
buttons.forEach(b=>b.onclick=()=>paint(b.dataset.k));
el('light').oninput=()=>paint();paint('strip');
const loads={board:'Controller',eyes:'Both eyes',lamp:'Lamp',extra:'Other 5 V',yaw:'Yaw drive',pitch:'Pitch drive'};
for(const [k,name] of Object.entries(loads)){
  const tag=document.createElement('small');tag.textContent=name;el('loads').appendChild(tag);
  for(const p of ['','P'])put('loads',k+p,'',M.ranges[k+p],name+(p?' peak':' sustained')+' mA');
}
const sources={wall:'5 V limit · mA',vm:'Motor supply · V',source9:'Higher rail · mA',eta:'Converter · %',reserve:'Reserve · %'};
for(const [k,name] of Object.entries(sources))put('sources',k,name,M.ranges[k]);
function budget(reset){
  const q={};
  for(const k in M.base){
    const i=el((sources[k]?'sources-':'loads-')+k);
    if(reset===true)i.value=M.base[k];q[k]=i.valueAsNumber;
  }
  let o;
  try{o=M.power(q)}catch(e){display('margin',e.message,false);el('budget').textContent='';return}
  const rows=[['lampBus','5 V · A'],['motors','Drives · A'],['combined','Combined · A'],['watts','Combined · W']];
  el('budget').innerHTML='<table><tr><th>Demand</th><th>Sustained</th><th>Peak</th></tr>'+rows.map(([key,name])=>'<tr><td>'+name+'</td><td>'+o.sustained[key].toFixed(3)+'</td><td>'+o.peak[key].toFixed(3)+'</td></tr>').join('')+'</table>';
  const w=o.wallAvailable-o.peak.lampBus,v=o.sourceAvailable-o.peak.combined;
  display('margin','5 V headroom '+w.toFixed(3)+' A. Combined headroom '+v.toFixed(3)+' A. '+((w<0||v<0)?'Check negative margins.':'Budget only.'),w>=0&&v>=0);
}
el('loads').oninput=el('sources').oninput=budget;el('clear').onclick=()=>budget(true);budget(true);
for(const [id,name,range,v] of [['air','Room · °C',[0,50],25],['watts','Source input · W',[.01,20],.25]]){
  put('thermal',id,name,range);el('thermal-'+id).value=v;
}
function heat(){
  const a=el('thermal-air'),w=el('thermal-watts');
  if(!a.checkValidity()||!w.checkValidity())return display('heat','Check thermal inputs.',false);
  const rise=40-a.valueAsNumber;
  display('heat',rise<=0?'No PLA temperature margin.':'Keep rise below '+rise.toFixed(1)+' °C. A screening bound at the plastic is '+(rise/w.valueAsNumber).toFixed(1)+' °C per watt.',rise<=0?false:undefined);
}
el('thermal').oninput=heat;heat();
