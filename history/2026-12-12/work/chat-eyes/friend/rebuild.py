"""Optional rebuild. Run in this folder after installing the dev tools listed in README.md."""
import json,re,subprocess
from pathlib import Path
here=Path(__file__).resolve().parent
old=(here/'index.html').read_text()
samples=json.loads(re.search(r'const samples=(\{[^\n]+\});',old).group(1))
assert set(samples)=={'poke','light','curious','sleep','greet','wake'}
model=subprocess.check_output(['esbuild','puppy.js','--bundle','--format=iife','--global-name=Falcon3D','--minify'],cwd=here).decode()
page=(here/'Page.template').read_text().replace('/*MODEL*/',model.replace('</script','<\\/script')).replace('/*AUDIO*/',json.dumps(samples)).replace('/*APP*/',(here/'app.js').read_text())
assert page.count('</script>')==2
(here/'index.html').write_text(page)
