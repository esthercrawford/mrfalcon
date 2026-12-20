from movie import *
rate=24
with open('chapters.txt','w') as cf,open('../../outputs/Mr-Falcon.srt','w') as subs:
 cf.write(';FFMETADATA1\ntitle=Mr Falcon • CAD walkthrough\n')
 def ts(t):
  ms=round(t*1000)
  return '00:%02d:%02d,%03d'%(ms//60000,ms//1000%60,ms%1000)
 index=0
 import textwrap
 for i,(s,e,cues) in enumerate(timing):
  cf.write(f'[CHAPTER]\nTIMEBASE=1/1000\nSTART={round(s*1000)}\nEND={round(e*1000)}\ntitle={cards[i][0]}\n')
  for l,h,txt in cues:
   txt=txt.replace('Mister Falcon','Mr Falcon')
   lines=textwrap.wrap(txt,39,break_on_hyphens=False)
   groups=[lines] if len(lines)<3 else [lines[:2],lines[2:]]
   for block in groups:
    index+=1
    end=h if block==groups[-1] else l+(h-l)*len(' '.join(block))/len(txt)
    subs.write(f'{index}\n{ts(l)} --> {ts(end)}\n'+'\n'.join(block)+'\n\n');l=end
cmd=f'ffmpeg -nostdin -loglevel error -y -f rawvideo -pix_fmt rgba -video_size {W}x{H} -framerate {rate} -i - -vf vflip,format=yuv420p -c:v libx264 -threads 5 -preset veryfast -crf 17 -g 48 video.mp4'.split()
proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
t=time.time()
for i,(s,e,_) in enumerate(timing):
 print(i,'elapsed',round(time.time()-t,1),flush=True)
 for frame in range(round(s*rate),round(e*rate)):
  proc.stdin.write(scene(i,(frame/rate-s)/(e-s)))
proc.stdin.close()
assert proc.wait()==0
