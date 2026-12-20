import math
import subprocess
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw

source = np.asarray(Image.open(sys.argv[1]).convert('RGB'))
height,width = source.shape[:2]
pivot = (632,473)
output_width,output_height = 1280, 854
rate = 30

def outline(points):
    supersample = 3
    mask = Image.new('L',(width*supersample,height*supersample))
    ImageDraw.Draw(mask).polygon([(x*supersample,y*supersample) for x,y in points],fill=255)
    return np.asarray(mask.resize((width,height),Image.Resampling.LANCZOS)).copy()

head = outline([
    (423,290),(428,270),(439,249),(456,230),(478,216),(501,208),(527,198),
    (550,187),(572,174),(593,163),(618,156),(634,151),(644,143),(637,130),
    (634,118),(639,115),(652,120),(676,120),(698,115),(717,111),(700,95),
    (702,88),(716,78),(737,69),(759,63),(781,61),(800,63),(818,69),
    (836,79),(851,93),(867,116),(881,118),(897,123),(914,137),(928,154),
    (940,176),(948,195),(951,209),(971,219),(994,235),(1016,258),
    (1040,282),(1060,307),(1074,332),(1079,353),(1075,377),(1065,400),
    (1056,416),(1045,429),(1029,433),(1009,433),(988,427),(970,418),
    (969,436),(962,461),(950,486),(933,505),(913,518),(886,526),
    (849,532),(803,533),(755,530),(710,523),(668,514),(630,505),
    (596,493),(568,481),(548,466),(545,451),(548,420),(542,396),
    (535,388),(519,389),(490,383),(468,376),(452,364),(438,348),
    (428,329),(423,308)
])
diffuser = outline([
    (709,499),(725,493),(754,491),(789,492),(820,495),(854,502),(879,509),
    (885,515),(877,521),(855,524),(824,524),(795,522),(764,519),(738,514),(717,508)
])
keep = outline([
    (526,479),(534,465),(544,459),(545,468),(557,479),(577,491),
    (603,503),(629,511),(657,520),(691,527),(731,533),(761,530),(774,525),
    (772,548),(759,559),(726,566),(694,564),(659,560),(625,552),
    (596,543),(569,533),(544,520),(529,508),(522,495)
])
removal = cv2.dilate(head,np.ones((23,23),np.uint8))
removal = np.minimum(removal,255-keep)
small_width,small_height = width//4,height//4
small = cv2.resize(source,(small_width,small_height),interpolation=cv2.INTER_AREA)
mask = cv2.resize(removal,(small_width,small_height),interpolation=cv2.INTER_AREA)
filled = cv2.inpaint(small,mask,5,cv2.INPAINT_TELEA)
filled = cv2.resize(filled,(width,height),interpolation=cv2.INTER_CUBIC)
remove_alpha = cv2.GaussianBlur(removal,(0,0),1.5).astype(np.float32)[...,None]/255
source = source.astype(np.float32)
plate = source*(1-remove_alpha)+filled*remove_alpha
alpha = cv2.GaussianBlur(head,(0,0),.8).astype(np.float32)/255
light_area = cv2.GaussianBlur(diffuser,(0,0),2).astype(np.float32)/255

ys,xs = np.ogrid[:height,:width]
desk_glow = np.exp(-.5*((xs-1025)/237)**2-.5*((ys-813)/112)**2)
beam_glow = np.exp(-.5*((xs-838)/114)**2-.5*((ys-592)/125)**2)
spill = desk_glow[...,None]*np.array([33,20,9],np.float32)+beam_glow[...,None]*np.array([38,24,9],np.float32)

# In the frontal three-quarter view, yaw moves the face more than the back
# of the skull. Vary that displacement smoothly across the head.
left,top,right,bottom = 300,5,1220,670
gx,gy = np.meshgrid(np.arange(left,right,dtype=np.float32),np.arange(top,bottom,dtype=np.float32))
front = 1/(1+np.exp(-(gx-680)/105))
jaw = np.exp(-.5*((gy-365)/158)**2)
yaw_dx = (.2+.8*front)*(.42+.58*jaw)
yaw_dy = ((gx-pivot[0])/420)*jaw
head_texture = source*alpha[...,None]
head_off = head_texture*(1-light_area[...,None]*.48)
head_on = head_texture
staged = [
    (0,8,0,0),(.5,8,0,0),(1.95,13,-1,0),(2.35,13,-1,0),
    (4.1,11,1,0),(4.52,11,1,0),(5.7,16,0,0),
    (7.12,-7,0,1),(8.15,-7,0,1),(9.6,8,0,0),
    (10.15,8,0,0)
]

def pose(t):
    for start, end in zip(staged,staged[1:]):
        if t <= end[0]:
            linear = (t-start[0])/(end[0]-start[0])
            ease = linear**3*(10+linear*(-15+6*linear))
            return tuple(a+(b-a)*ease for a,b in zip(start[1:],end[1:]))
    return staged[-1][1:]

def render(t):
    pitch,yaw,power=pose(t)
    inv = cv2.invertAffineTransform(cv2.getRotationMatrix2D(pivot,pitch,1))
    map_x = inv[0,0]*gx+inv[0,1]*gy+inv[0,2]
    map_y = inv[1,0]*gx+inv[1,1]*gy+inv[1,2]
    map_x -= 52*yaw*yaw_dx + yaw*(gx-pivot[0])*.04
    map_y -= 13*yaw*yaw_dy
    maps = map_x.astype(np.float32),map_y.astype(np.float32)
    a = cv2.remap(alpha,*maps,cv2.INTER_LINEAR)
    tex = cv2.remap(head_off+(head_on-head_off)*power,*maps,cv2.INTER_LINEAR)
    result=plate-spill*(1-power)
    result[top:bottom,left:right] = result[top:bottom,left:right]*(1-a[...,None])+tex
    result=np.clip(result,0,255).astype('uint8')
    return cv2.resize(result,(output_width,output_height),interpolation=cv2.INTER_AREA)

if __name__=='__main__':
    for t,name in [(2.15,'left'),(4.3,'right'),(5.7,'up'),(7.8,'down')]:
        Image.fromarray(render(t)).save(f'work/falcon-{name}.jpg',quality=91)
    if '--stills' in sys.argv:
        sys.exit(0)
    command=['ffmpeg','-v','error','-y','-f','rawvideo','-pixel_format','rgb24',
             '-video_size',f'{output_width}x{output_height}','-framerate',str(rate),
             '-i','-','-an','-c:v','libx264','-preset','fast','-crf','18',
             '-pix_fmt','yuv420p','-movflags','+faststart','outputs/mr-falcon-motion.mp4']
    with subprocess.Popen(command,stdin=subprocess.PIPE) as encoder:
        for i in range(round(staged[-1][0]*rate)):
            encoder.stdin.write(render(i/rate).tobytes())
        encoder.stdin.close()
        if encoder.wait():
            raise RuntimeError('Video encoding failed')
