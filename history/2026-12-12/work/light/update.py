from pathlib import Path
p=Path('outputs/Falcon-Prep/electrical')
a=p/'model.js';s=a.read_text()
if 'cartridge' not in s:
 s=s.replace('    target:', '    cartridge:{pitch:-8,yaw:0,aim:52,beam:60,flux:60,transmission:73,near:140,height:0,cartridge:true},\n    target:').replace('    const f = 35+', '    const reach=data.cartridge?53.95:52.05,drop=data.cartridge?60.5:59;\n    const f = 35+').replace('52.05*Math','reach*Math').replace('59*Math','drop*Math')
 a.write_text(s)
 a=p/'desk.js';s=a.read_text().replace('function paint(k){','let activeCase;\nfunction paint(k){\n  if(k)activeCase=k;').replace('String(b.dataset.k===k)','String(b.dataset.k===activeCase)').replace('  const input={};','  const input={cartridge:activeCase==="cartridge"};').replace("el('axis').textContent='Axis on page plane","el('axis').textContent=(input.cartridge?'Trial cartridge · ':'Original seat · ')+'Axis on page plane")
 a.write_text(s)
 a=p/'desk.html';s=a.read_text().replace('Reading optic target</button>', 'Original optic target</button><button data-k="cartridge">Trial cartridge</button>');a.write_text(s)
