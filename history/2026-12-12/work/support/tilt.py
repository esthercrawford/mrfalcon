from pathlib import Path
p=Path('work/support')
s=(p/'cradle.fs').read_text()
s=s.replace(' annotation {"Name":"Anchor height"}\n isLength(definition.anchor,{(millimeter):[94,96,98]} as LengthBoundSpec);',' annotation {"Name":"Spring line rearward"}\n isAngle(definition.anchor,{(degree):[5.5,6,7]} as AngleBoundSpec);').replace('"anchor":96*millimeter','"anchor":6*degree')
s=s.replace('const hz=definition.anchor/millimeter;','const rake=definition.anchor;\nconst hz=185-89*cos(rake);\nconst lowY=-35+89*sin(rake);\nconst highY=-35+32*sin(rake);').replace('const upperZ=185-armRadius;','const upperZ=185-armRadius*cos(rake);').replace('9.25,-35,162.5','9.25,highY,upperZ+9.5').replace('9.25,-27.75,hz-1),vector(16.5,23.5,12)','9.25,(lowY-4.5-16)/2,hz-1),vector(16.5,-16-lowY+4.5,12)')
s=s.replace(' const pivotZ=isUpper?', ' const pinY=isUpper?highY:lowY;\n const pivotZ=isUpper?').replace(',-35,pivotZ',',pinY,pivotZ').replace('armRadius*sin(definition.nod)','armRadius*sin(definition.nod+rake)').replace('armRadius*cos(definition.nod)','armRadius*cos(definition.nod+rake)').replace('vector(postX,-35,hz)','vector(postX,lowY,hz)')
(p/'cradle.fs').write_text(s)
(p/'test.fs').write_text(s)
