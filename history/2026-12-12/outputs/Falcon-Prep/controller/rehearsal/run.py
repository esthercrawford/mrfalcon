"""Run from any directory. Requires a C++17 compiler, Node and jsdom 24."""
from pathlib import Path
import subprocess,tempfile,os,json
root=Path(__file__).resolve().parent
def run(*args,**kw):
 return subprocess.run(args,check=True,cwd=root,**kw)
with tempfile.TemporaryDirectory() as tmp:
 exe=str(Path(tmp)/'test')
 def compile_file(src,*flags):
  run(os.environ.get('CXX','c++'),'-std=c++17','-Wall','-Wextra','-I.',src,*flags,'-o',exe)
 compile_file('conversation.cpp','-O2')
 run(exe)
 compile_file('pixels.cpp','-O2')
 run(exe)
 compile_file('../test.cpp')
 run(exe)
 for name,lcd,lamp in [('bench',0,0),('lamp',0,1),('eyes',1,0),('optics',1,1)]:
  compile_file('loop.cpp',f'-DENABLE_LCD={lcd}',f'-DENABLE_LAMP={lamp}')
  lines=run(exe,capture_output=True,text=True).stdout.splitlines()
  frames=dict(line.split(' ',1) for line in lines)
  run('node','usb.cjs',input=json.dumps([name,lcd,lamp,frames]),text=True)
