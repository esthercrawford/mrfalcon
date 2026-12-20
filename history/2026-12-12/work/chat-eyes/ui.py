from pathlib import Path
d=Path('outputs/Falcon-Prep/friend')
p=d/'server.py'
s=p.read_text().replace('serial=(), microphone','serial=(self), microphone')
p.write_text(s)
p=d/'Page.template'
s=p.read_text().replace('</style>', '''#try{border:1px solid #9c5260;color:#742b3a;padding:8px 13px;background:#fff6f1}
#try:hover{background:#f8e5dc}
details{border-top:1px solid #e3dacf;padding-top:9px;margin-top:12px}
summary{cursor:pointer;color:#684952;font-size:13px;font-weight:550}details p{margin:7px 0}#eyeCue{color:#4f6e59}
#linkEyes{font-size:13px;padding:7px 14px}.actions{row-gap:7px}
@media(min-width:851px){article{gap:16px}#thread{height:clamp(132px,19vh,204px)}}
</style>''').replace('<h1>Mr Falcon</h1>', '''<div class="row spread"><h1>Mr Falcon</h1><button id="try">Try a conversation</button></div>''')
s=s.replace('<p id="privacy"></p></footer>', '''<p id="privacy"></p>
<details><summary>Eye displays &nbsp;·&nbsp; <span id="eyeCue">Rest</span></summary>
<p>Optional USB test. Use only the checked eyes-only controller. Disconnect lamp and motor drivers first. Close the bench console before connecting. Opening USB can reset the board.</p>
<button id="linkEyes" disabled>Connect eyes</button>
<p id="eyeLink" role="status">Screen preview. No USB device connected.</p>
</details></footer>''')
s=s.replace('/*APP*/','const eyeFrames=/*FRAMES*/;\n/*EXPRESSIONS*/\n/*APP*/')
p.write_text(s)
p=d/'rebuild.py'
s=p.read_text().replace('page=(here/', '''import tempfile
with tempfile.TemporaryDirectory() as tmp:
 exe=str(Path(tmp)/'cues')
 subprocess.run(['c++','-std=c++17',str(here.parent/'controller/rehearsal/conversation.cpp'),'-o',exe],check=True)
 frames=subprocess.check_output([exe,'--json']).decode().strip()
 assert [len(t) for t in json.loads(frames)]==[120]*8
page=(here/''').replace(".replace('/*APP*/',", ".replace('/*FRAMES*/',frames).replace('/*EXPRESSIONS*/',(here/'expressions.js').read_text()).replace('/*APP*/',")
p.write_text(s)
p=d/'puppy.js'
s=p.read_text().replace('oval(iris,eye,0,.004,.048,.137,.151,.096);','iris.userData.pupil=oval(iris,eye,0,.004,.048,.137,.151,.096);')
s=s.replace('l.userData.iris.position.y=p.glance;', '''l.userData.iris.position.y=p.glance;
   let pupil=l.userData.iris.userData.pupil;
   pupil.scale.x=.137*p.dilation;pupil.scale.y=.151*p.dilation;''')
p.write_text(s)
