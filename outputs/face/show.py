import vtk as v,json
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
data=json.loads(Path('../../../../2026-12-12/i-w/work/prep/buildstudy/I/model.json').read_text())
im=Image.new('RGB',(1600,760),'#eff4f7')
for j,ids in enumerate([[686],[686,553,608,693,647,650,653,732,735,738,742,745,749,752,755,758,761,772,776,777]]):
 r=v.vtkRenderer();r.SetBackground(239/255,244/255,247/255)
 win=v.vtkRenderWindow();win.SetOffScreenRendering(1);win.AddRenderer(r);win.SetSize(1500,1200)
 for k,name,c,_,points,faces in data:
  if int(k[1:]) not in ids:continue
  p=v.vtkPoints();cells=v.vtkCellArray()
  for x in points:p.InsertNextPoint(*x)
  for f in faces:cells.InsertNextCell(3,f)
  d=v.vtkPolyData();d.SetPoints(p);d.SetPolys(cells)
  n=v.vtkPolyDataNormals();n.SetInputData(d);n.SetFeatureAngle(50)
  m=v.vtkPolyDataMapper();m.SetInputConnection(n.GetOutputPort())
  a=v.vtkActor();a.SetMapper(m);a.GetProperty().SetColor(*(c if j else [.35,.62,.73]));a.GetProperty().SetAmbient(.23);a.GetProperty().SetDiffuse(.78);r.AddActor(a)
 cam=r.GetActiveCamera();cam.SetFocalPoint(0,-35,196);cam.SetPosition(100 if j else 160,-650,286);cam.SetViewUp(0,0,1);cam.ParallelProjectionOn();cam.SetParallelScale(97);r.ResetCameraClippingRange()
 win.Render();fil=v.vtkWindowToImageFilter();fil.SetInput(win);fil.Update();out=v.vtkPNGWriter();out.SetInputConnection(fil.GetOutputPort());out.SetFileName('view.png');out.Write()
 im.paste(Image.open('view.png').resize((750,600)),(25+j*800,33));win.Finalize()
Path('view.png').unlink()
draw=ImageDraw.Draw(im)
for x,title,sub in [(400,'Front shell','Two openings for the round displays'),(1200,'Assembled preview','Eyes, ears, brows, tufts, muzzle and nose')]:
 for y,s,i in [(658,title,34),(705,sub,22)]:draw.text((x,y),s,font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',i,int(i==34)),fill='#173248',anchor='mm')
im.resize((1200,570)).save('Falcon-face.png')
