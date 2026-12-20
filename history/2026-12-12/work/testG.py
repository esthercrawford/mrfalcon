p='work/falcon.fs'
s=open(p).read()
q='''
const eyeL=qUnion([v608,v611,v624,v627,v634,v637,v644]);
const eyeR=qUnion([v693,v696,v709,v712,v719,v722,v729]);
const eyePair=qUnion([eyeL,eyeR]);
const headDrive=qUnion([v114,v199,v202,v205,v218,v252,v255,v258]);
println(["eyes across",evDistance(context,{"side0":eyeL,"side1":eyeR}).distance/millimeter,"to pitch",evDistance(context,{"side0":eyePair,"side1":headDrive}).distance/millimeter]);
'''
s=s.replace('const pivot=',q+'const pivot=').replace('println([a,','println([a,evDistance(context,{"side0":eyePair,"side1":yokeSet}).distance/millimeter,')
open(p,'w').write(s)
