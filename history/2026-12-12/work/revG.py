s=open('work/f.py').read().replace('FalconF','FalconG').replace('falconF','falconG').replace('231.0),2.5,30','224.0),2.5,16').replace('247.4),5.6','233.4),5.6').replace('i*10,-29,256,8,20','i*10,-29,249,8,34')
s=s[:s.index(' for label,x,y,z')]+s[s.index("src=open('outputs/Falcon-E"):]
s=s.replace("part('Face - crown",open('work/eyeG').read()+"part('Face - crown")
open('work/g.py','w').write(s)
