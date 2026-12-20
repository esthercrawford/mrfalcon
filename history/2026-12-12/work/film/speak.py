import os,espeakng_loader as es
os.environ['PHONEMIZER_ESPEAK_LIBRARY']=es.get_library_path()
os.environ['ONNX_NUM_THREADS']='4'
import kokoro_onnx as ko, soundfile as sf, numpy as np, json
k=ko.Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
lines=[l.strip().split('|') for l in open('script')]
audio=[];timing=[];pos=0;sr=24000
def gap(t):
 global pos
 audio.append(np.zeros(int(t*sr)));pos+=len(audio[-1])
for i,row in enumerate(lines):
 a=pos;gap(.52 if i else 1)
 ts=[]
 for j,s in enumerate(row):
  name=f'voice{i}_{j}.wav'
  if not os.path.exists(name):
   v,_=k.create(s,voice='af_heart',speed=1.04,lang='en-us')
   sf.write(name,v,sr)
  v,_=sf.read(name)
  ts.append([pos/sr,(pos+len(v))/sr,s])
  audio.append(v);pos+=len(v);gap(.34 if not j else (.57 if i!=11 else 1.45))
 timing.append([a/sr,pos/sr,ts]);print(i,round((pos-a)/sr,2),pos/sr)
sf.write('voice.wav',np.concatenate(audio),sr)
json.dump(timing,open('timing.json','w'))
