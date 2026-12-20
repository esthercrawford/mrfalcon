from pathlib import Path
base=Path('outputs/Falcon-Prep')
for sub,envs in [('controller',['bench','lamp','eyes','optics']),('monday/encoder',['sensor'])]:
 f=base/sub/'platformio.ini'
 s=f.read_text().split('; Optional N16R8')[0].rstrip()+'\n\n; Optional N16R8 targets. Verify module and pinout before upload.\n'
 for env in envs:
  s+='''
[env:%s_n16r8]
extends = env:%s
board_upload.flash_size = 16MB
board_upload.maximum_size = 16777216
board_build.partitions = default_16MB.csv
board_build.arduino.memory_type = qio_opi
build_flags = ${env:%s.build_flags} -DBOARD_HAS_PSRAM
'''%(env,env,env)
 f.write_text(s)
