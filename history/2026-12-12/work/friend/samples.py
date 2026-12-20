import sys,subprocess
sys.path.insert(0,'outputs/Falcon-Prep/friend')
import server as f
f.load_voice()
for key,text in [('greet',"Hi, I'm Mr. Falcon. What are we working on today?"),('poke',"One for you. One for good luck."),('sleep',"I'll keep the desk warm. Goodnight."),('wake',"I'm up! Did someone say walk?"),('curious',"You've got my full attention. Even the floppy bits."),('light',"There you go. A little sunshine for your desk.")]:
 subprocess.run(['ffmpeg','-loglevel','error','-y','-i','-','-b:a','64k','work/friend/'+key+'.mp3'],input=f.speak(text),check=True)
