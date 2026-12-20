import cadquery as cq
a=cq.Assembly.load('Falcon-B.step')
for n,q in list(a.objects.items())[:5]:print(n,type(q.obj),q.color)
