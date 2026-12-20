import csv
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.units import mm
from reportlab.lib.pagesizes import letter
c=Canvas("Fit-check.pdf",pagesize=letter)
c.setTitle("Mr. Falcon / A2 • Actual-size checks")
def label(x,y,text,sz=10,b=False):
 c.setFillColorRGB(.075,.19,.26);c.setFont("Helvetica-Bold" if b else "Helvetica",sz);c.drawString(x*mm,y*mm,text)
def board(b,x,y,w,h):
 label(x,y+h+4,b.upper()+'    /    %g x %g mm'%(w,h),9,True)
 c.setLineWidth(.45);c.setStrokeColorRGB(.12,.28,.36);c.rect(x*mm,y*mm,w*mm,h*mm)
 for p in csv.DictReader(open(b+'/Pins.csv')):
  u=x+float(p['x_mm']);v=y+h-float(p['y_mm']);r=float(p['Drill'])/2
  c.setFillColorRGB(*((.04,.38,.4) if p['Ref'].startswith('J') else (.7,.75,.76)))
  c.circle(u*mm,v*mm,r*mm,stroke=0,fill=1)
  if p['Pin']=='1' and not p['Ref'].startswith('H'):
   c.setStrokeColorRGB(.76,.26,.05);c.circle(u*mm,v*mm,.94*mm,stroke=1)
def ruler(x,y,L):
 c.setStrokeColorRGB(.04,.38,.4)
 c.line(x*mm,y*mm,(x+L)*mm,y*mm)
 for a in [x,x+L]:c.line(a*mm,(y-1)*mm,a*mm,(y+1)*mm)
 label(x,y+2,'%g mm'%L,8,True)
label(17,257,'Mr. Falcon   /   A2 fit checks',21,True)
label(17,247,'Use US Letter at Actual Size (100%). Turn off Fit to page. Check the ruler first.')
ruler(17,235,50)
label(17,223,'1    Compare the two pin rows',13,True)
label(17,216,'Power disconnected. Leave installed modules in place. Use a spare module or measure with a ruler.')
for x,L,n in [(23,25.40,'ESP32-S3'),(116,15.24,'TMC2209')]:
 ruler(x,197,L);label(x,188,n,10,True)
label(17,179,'Measure from the center of one pin to the center of the pin directly across. Count each row.')
label(17,172,'Expected ESP32-S3    22 per side.     TMC2209    8 per side.     Pin pitch    2.54 mm.')
label(17,158,'2    Compare the board outlines',13,True)
label(17,151,'Component side facing you. Orange rings indicate pin 1. Keep the paper flat.')
board('control',22,79,54,57);board('power',115,98,50,38)
label(22,73,'USB end',9,True)
label(17,58,'3    Send back',13,True)
label(17,50,'The two measured spans, pin counts and a clear top photo of each module with its markings visible.')
label(17,43,'Include the motor label and the inside of the base with a ruler if available.')
label(17,29,'No powered test, soldering, rewiring or changes to the current assembly.',10,True)
c.showPage()
label(17,257,'External cutoff board   /   A2',20,True)
label(17,247,'Separate low-voltage enclosure. This outline excludes cable exits, switches and mounting clearance.')
ruler(17,233,50)
board('pod',32,113,118,93)
label(17,94,'Review only. Do not use as a drill guide or to assemble a powered device.',10,True)
c.save()
