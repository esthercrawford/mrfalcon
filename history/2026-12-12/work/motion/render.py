import base64
from pathlib import Path
p=Path('outputs/Falcon-Prep')
svg=(p/'console/index.html').read_text().split('Side sketch of whole head nod">')[1].split('</svg>')[0]
html=(p/'motion/Lab.template').read_text().replace('PROFILE',svg).replace('WASMBASE64',base64.b64encode(Path('work/motion/lab.wasm').read_bytes()).decode())
(p/'motion/Lab.html').write_text(html)
