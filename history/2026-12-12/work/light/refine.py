from pathlib import Path
d=Path('work/light')
s=(d/'study.fs').read_text().replace('-10,-6,5),vector(5,5,5)','-10,-6,4.5),vector(5,5,6)').replace('6.95','7.50') if False else (d/'study.fs').read_text().replace('-10,-6,5),vector(5,5,5)','-10,-6,4.5),vector(5,5,6)').replace('[0,6.95,9]','[0,7.5,9]').replace('"setback":6.95','"setback":7.5')
s=s.replace(' annotation {"Name":"Neutral cable centerlines"}\n definition.showRoute is boolean;','').replace('"showRoute":false,','')
s=s[:s.index('if(definition.showRoute')]+s[s.index('println(["collar seam'):]
s=s.replace('const parts=qBodyType','''for(var measured in [v686,v553,v772]){
 println(["revised",evVolume(context,{"entities":measured})/millimeter^3,evApproximateCentroid(context,{"entities":measured})/millimeter]);
}
const parts=qBodyType''')
(d/'study.fs').write_text(s)
(d/'test.fs').write_text(s)
