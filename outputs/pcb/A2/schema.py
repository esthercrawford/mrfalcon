from layout import *
import uuid
def uid(*s):return str(uuid.uuid5(uuid.NAMESPACE_DNS,'mr-falcon-'+name+'-'.join(map(str,s))))
def fx(h=1.05):return f'(effects (font(size {h} {h})))'
def prop(a,b,x,y,hide=False):return f'(property "{a}" "{b}" (at {x} {y} 0) (effects (font(size 1.1 1.1)){" hide" if hide else ""}))'
def at(x):return round(x*1.27,3)
sym=[];el=[];project='Falcon-'+name+'-A2'
for j,r in enumerate(bom):
 if r.startswith('H'):continue
 pp=[q for q in pads if q[0]==r]
 count=len(pp)
 left=6+(j//1%5)*84
 # pack in five lanes
 if not sym:lanes=[27]*5
 i=lanes.index(min(lanes));left=14+i*84;top=lanes[i];lanes[i]+=count*3+22
 x=at(left+12);y=at(top)
 desc=bom[r]
 props=lambda x,y:prop('Reference',r,x,y-6)+prop('Value',desc,x,y-3.5)+prop('Footprint','Falcon:'+r,x,y,True)+prop('Datasheet','',x,y,True)
 pins=[];ids=[]
 for _,k,_,_,n,dr,d in pp:
  a=at(3*(k-1));v=round(y+a,4);u=round(x+15.24,4)
  typ='passive';pin=str(k)
  if r=='U1' and name=='control':
   pin='1A 1B 1Y 2A 2B 2Y GND 3Y 3A 3B 4Y 4A 4B VCC'.split()[k-1]
   typ='output' if 'Y' in pin else 'input' if pin not in ['GND','VCC'] else 'passive'
  if r.startswith('U') and name=='power':
   pin=['IN','GND','OUT'][k-1];typ='power_out' if k==3 else 'passive'
  if name=='pod':
   pin=__import__("layout").pins[r][k-1]
   if r in ['U1','U2','U3','U4'] and pin not in ['VCC','GND','C1','C2','RC1','RC2']:
    typ='output' if pin.startswith(('Q','nQ','Y')) else 'input'
   if r in ('U5','U6'):typ='open_collector' if pin.startswith('OUT') else 'input' if pin.startswith('IN') else 'passive'
   if r=='U7' and k==3:typ='power_out'
   if r=='A1' and n!='-':typ='output' if n in ['GO','START','KICK','ALLOW'] else 'passive' if n in ['GND','V5'] else 'input'
  elif r=='K1':pin=['A','K','SW','SW'][k-1]
  if r.startswith('J') and name=='control':
   if r=='J1':pin='3V3 3V3 RST 4 5 6 7 15 16 17 18 8 3 46 9 10 11 12 13 14 5V GND'.split()[k-1]
   elif r=='J2':pin='GND TX RX 1 2 42 41 40 39 38 37 36 35 0 45 48 47 21 20 19 GND GND'.split()[k-1]
   elif r in ['J3','J5']:pin='EN MS1 MS2 RX TX CLK STEP DIR'.split()[k-1]
   else:pin='VS GND A2 A2 B1 B2 VIO GND'.split()[k-1]
   if n!='-':
    if r in ['J1','J2']:
     typ='input' if n in ('TAG','HY','HP','MIC') else 'passive' if n in ('GND','SYS5') else ('power_out' if k==1 else 'passive') if n=='VIO' else 'output'
    elif r in ['J3','J5']:typ='input'
    else:typ='power_in' if pin=='VIO' else 'passive' if pin in ('VS','GND') else 'output'
  pins.append(f'(pin {typ} line (at 15.24 {-a} 180)(length 3.81)(name "{pin}" {fx()})(number "{k}" {fx(.9)}))')
  ids.append(f'(pin "{k}" (uuid {uid(r,k)}))')
  if n=='-':el.append(f'(no_connect(at {u} {v})(uuid {uid(r,k,"nc")}))')
  else:
   w=round(u+5.08,4)
   el.append(f'(wire(pts(xy {u} {v})(xy {w} {v}))(stroke(width 0)(type default))(uuid {uid(r,k,"w")}))')
   el.append(f'(label "{n}" (at {w} {v} 0)(effects(font(size 1.05 1.05))(justify left bottom))(uuid {uid(r,k,"l")}))')
 inside=f'(pin_names(offset 1.27))(in_bom yes)(on_board yes){props(0,0)}(symbol "{r}_1_1"(rectangle(start -11.43 2.54)(end 11.43 {-a-2.54})(stroke(width 0.25)(type default))(fill(type background))){"".join(pins)}))'
 sym.append(f'(symbol "Falcon:{r}"'+inside)
 Path('Falcon-'+r+'.tmp').write_text(f'(symbol "{r}"'+inside)
 el.append(f'(symbol(lib_id "Falcon:{r}")(at {x} {y} 0)(unit 1)(in_bom yes)(on_board yes)(uuid {uid(r)}){props(x,y)}{"".join(ids)}(instances(project "{project}"(path "/{uid()}"(reference "{r}")(unit 1)))))')
print(lanes)
Path(project+'.kicad_sch').write_text(f'(kicad_sch(version 20231120)(generator eeschema)(uuid {uid()})(paper "A1")(title_block(title "Mr Falcon / {name}")(rev "A2 - REVIEW ONLY"))(lib_symbols {"".join(sym)})(text "FALCON   /   {name.upper()}     •     A2   ENGINEERING REVIEW" (exclude_from_sim no)(at 17.78 15.24 0)(effects(font(size 2 2))(justify left bottom))(uuid {uid("header")})){"".join(el)}(sheet_instances(path "/" (page "1"))))')
files=sorted(Path('.').glob('Falcon-*.tmp'))
Path('Falcon.kicad_sym').write_text('(kicad_symbol_lib(version 20231120)(generator kicad_symbol_editor)'+''.join(f.read_text() for f in files)+')')
for f in files:f.unlink()
Path('sym-lib-table').write_text('(sym_lib_table (version 7) (lib (name "Falcon")(type "KiCad")(uri "${KIPRJMOD}/Falcon.kicad_sym")(options "")(descr "")))')
