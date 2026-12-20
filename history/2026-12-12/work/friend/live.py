import sys,pathlib
d=pathlib.Path('work/friend')
sys.path.insert(0,'outputs/Falcon-Prep/friend')
import server as f
f.load_voice();print('Voice',bool(f.voice))
if f.voice:
 b=f.speak("I'm Mr. Falcon. Let's try the double poke.");(d/'sample.wav').write_bytes(b)
 try:print('Transcribed',f.transcribe(b,'audio/wav')[:90])
 except Exception as e:print('stt failed',type(e).__name__,getattr(e,'code',0))
try:
 t=[dict(role='user',content='My imaginary pet frog is named Pickle. Say hi in one sentence.')]
 r=f.reply(t);print('Reply',r[:100])
 t.extend([dict(role='assistant',content=r),dict(role='user',content="What was my frog's name?")]);print('Memory',f.reply(t)[:95])
except Exception as e:print('chat failed',type(e).__name__,getattr(e,'code',0))
