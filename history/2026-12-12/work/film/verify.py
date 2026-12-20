import subprocess as sp,json, numpy as np
f='../../outputs/Mr-Falcon-Walkthrough.mp4'
t=json.load(open('timing.json'))
probe=json.loads(sp.check_output(['ffprobe','-v','error','-of','json','-show_streams','-show_chapters',f]))
print(len(probe['chapters']),[(s['codec_name'],s.get('duration'),s.get('nb_frames')) for s in probe['streams']])
assert len(probe['chapters'])==12
assert abs(float(probe['streams'][0]['duration'])-t[-1][1])<.06
assert {'h264','aac','mov_text'}<=set(s['codec_name'] for s in probe['streams'])
a=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',f,'-vn','-ar','16000','-ac','1','-f','f32le','-']),dtype='f4')
for start,end,cues in t:
 for st,en,txt in cues:
  v=a[int(st*16000):int(en*16000)]
  assert np.mean(v*v)>.00001
print('All 24 narration segments have audio. Peak',max(abs(a)))
sp.run(['ffmpeg','-loglevel','error','-xerror','-y','-i',f,'-vf','fps=1/11.5,scale=384:216,tile=3x4','-frames:v','1','actual.jpg'],check=True)
