import tkinter as tk, time, serial
from serial.tools.list_ports import comports
ports=[x for x in comports() if x.device=='/dev/cu.usbDEVICE' and x.serial_number=='DEVICE_SERIAL' and (x.vid,x.pid)==(0x1a86,0x55d3)]
assert len(ports)==1
s=serial.Serial(port=None,baudrate=115200,timeout=.35,write_timeout=.4,exclusive=True)
s.dtr=False;s.rts=False;s.port=ports[0].device
def idle():
 s.write(b'STOP\n');s.flush()
 line=s.readline().strip();print(line)
 return line==b'IDLE'
w=tk.Tk();w.withdraw();w.title('Mr. Falcon   •   Motor test')
bg='#102336'; w.configure(bg=bg); w.attributes('-topmost',True)
w.geometry(f'650x365+{max(0,(w.winfo_screenwidth()-650)//2)}+100')
def label(font,color):
 a=tk.Label(w,font=('Helvetica',font,'bold'),bg=bg,fg=color,wraplength=610);a.pack(pady=9);return a
tag=label(15,'#79dfcd');title=label(32,'white');body=label(19,'#e4edf7')
foot=tk.Frame(w,bg=bg);foot.pack(side='bottom',pady=20)
warn=label(15,'#ffc693')
phase='setup'
report=b''
def show(key,h,t,b,buttons,warning=''):
 global phase
 phase=key; print(key,flush=True)
 tag.config(text=h);title.config(text=t);body.config(text=b);warn.config(text=warning)
 for item in foot.winfo_children(): item.destroy()
 for name,func in buttons:
  tk.Button(foot,text=name,font=('Helvetica',17,'bold'),command=func).pack(side='left',padx=9)
def finish():
 if phase=='done':return
 try:print('stop',idle())
 except Exception as ex:print(ex)
 if b'BOOT=0 PULSES=0' in report:
  show('done','NO PULSES   •   BOOT NOT DETECTED','Switch Output OFF','The five-second window closed. Leave BOOT released.',[('Output is OFF',w.destroy)])
 elif b'PULSES=160 END=LIMIT' in report:
  show('done','160 PULSES COMMANDED','Release BOOT','Switch bench Output OFF now.',[('Output is OFF',observed)])
 else:
  show('done','TEST STOPPED','Release BOOT','Switch bench Output OFF now.',[('Output is OFF',w.destroy)])
def observed():
 def save(v):
  print('Current:',v);w.destroy()
 show('result','OUTPUT OFF','Did the amps rise?','Compare the middle reading with 0.004 A.',[(i,lambda i=i:save(i)) for i in ['Yes','Stayed at 0.004','Unsure']])
def poll():
 global report
 if phase!='run':return
 try:
  if s.in_waiting:
   report=s.readline();print('Result',report);finish();return
  if time.monotonic()>deadline:finish();return
  w.after(40,poll)
 except Exception as ex:print(ex);finish()
def go():
 global deadline
 if phase!='ready':return
 try:
  if s.in_waiting or not idle():finish();return
  s.write(b'ARM PITCH 160\n');s.flush();a=s.readline().strip();print(a)
  if a!=b'ARMED 160 5s - hold BOOT':finish();return
  deadline=time.monotonic()+10.4
  show('run','WATCH THE MIDDLE NUMBER ON THE SUPPLY','HOLD BOOT NOW','Hold the ESP32 button labeled BOOT until this message changes.',[('Stop now',finish)],'Red C.C. or unexpected motion? Release BOOT and switch Output OFF.')
  w.bell();poll()
 except Exception as ex:print(ex);finish()
def ready():
 show('ready','2   /   2      •      KEEP BOOT RELEASED','Turn Output ON','At green 12 V, get a finger ready over BOOT.\nClick Start, then press BOOT when prompted.',[('Cancel',finish),('Start',go)],'Red C.C. or unexpected motion? Switch Output OFF and cancel.')
def close():
 if phase in ('done','result'):w.destroy()
 else:finish()
w.protocol('WM_DELETE_WINDOW',close)
w.bind('<Escape>',lambda e:close())
with s:
 for _ in range(80):
  line=s.readline()
  if b'FALCON PITCH IDLE' in line or (not line and idle()):break
 else:raise RuntimeError('No idle confirmation')
 time.sleep(1)
 assert idle()
 show('setup','1   /   2      •      BELT OFF, MOTOR SECURED, HANDS CLEAR','Leave Output OFF','Check the supply settings.\n12.00 V     •     0.100 A limit',[('Cancel',finish),('Settings match',ready)])
 w.deiconify();w.lift();w.focus_force()
 w.after(150000,lambda:finish() if phase in ('setup','ready') else None)
 w.after(240000,w.destroy)
 try:w.mainloop()
 finally:print('Final idle',idle())
