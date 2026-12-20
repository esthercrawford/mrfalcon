from pathlib import Path
d=Path('work/guide')
s=(d/'original.html').read_text()
s=s.replace('</style>','''#guide{margin:15px 0}#mark{background:#216759;color:white}#guide table{width:100%;text-align:left;font-size:14px;white-space:nowrap;font-variant-numeric:tabular-nums;border-collapse:collapse}th,td{padding:8px;border-bottom:1px solid #deded6}#result{font-weight:600;margin:8px 0}.hint{font-size:14px;color:#465e65}</style>''').replace('<aside>',(d/'panel').read_text()+'<aside>')
s=s.replace("function clearReading(k){current=base=null;recent=[];show(k)}","function clearReading(k){invalidate(states[k][0]);current=base=null;recent=[];show(k);guide()}")
s=s.replace("let busy=connecting", "guide();let busy=connecting")
s=s.replace('let q=parse(line);last=performance.now();',"""let q=parse(line);
 if(source==='USB'&&performance.now()-last>500&&current!==null)clearReading('STALE');
 last=performance.now();""")
s=s.replace("show(k);buttons();","show(k);sampleGuide(q,issue,k);buttons();")
s=s.replace("base=current;recent=[];msg('Local", "base=current;recent=[];windowRows=[];guide();msg('Local")
s=s.replace("a.download='Falcon-'+source+'-'+$('unit').value+'.csv'",'a.download=filename()')
s=s.replace("if(overflow||buffer.startsWith('FENC1,'))","if(overflow||buffer.startsWith('FENC1,')||(rows.length&&buffer.trim()))")
s=s.replace('</script>',(d/'guide').read_text()+'</script>')
Path('outputs/Falcon-Prep/monday/Probe.html').write_text(s)
