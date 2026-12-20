p='design.py'
s=open(p).read().replace('0,32,78.5,3,19','0,32,81,3,14').replace('-22,0,194,3,16','-19.5,0,194,3,11')
s=s.replace('paw=rr(i*31,-78,15,50,46,32,15)',"paw=cq.Workplane(obj=b(i*31,-78,15,50,46,30,20)).edges('>Z').fillet(14).val()").replace('haunch=rr(i*68,9,23,40,74,50,19)',"haunch=cq.Workplane(obj=b(i*68,9,23,40,74,46,19)).edges('>Z').fillet(17).val()")
s=s[:s.index('muzzle=union')]+"""muzzle=cq.Workplane(obj=b(0,-59,168,54,14,17,8,'Y')).edges('<Y').fillet(6).val()
add('25_muzzle',muzzle,'ivory',2,'-Y')
nose=cq.Workplane(obj=b(0,-70,171,18,8,11,5,'Y')).edges('<Y').fillet(4).val()
add('26_nose',nose,'brown',2,'-Y')
tuft=cq.Workplane(obj=b(0,-14,218,26,27,8,11)).edges('>Z').fillet(6).val()
add('27_tuft',tuft,'ivory',2)
"""+s[s.index("assy.export"):]
s=s.replace("shell=cut(shell,*[c(i*63","shell=cut(shell,*[c(i*16,51,172,3.5,10,Y) for i in S],*[c(i*63")
s=s.replace('c(0,-61,148,5,26,Y)','c(0,-61,148,5,26,Y),b(0,-66,154,6,14,13)')
s+=open('../../work/sweep').read()
open(p,'w').write(s)
