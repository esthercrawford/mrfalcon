import math
import subprocess
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

# Reuse the traced head, fixed ear cap, and desk from the branded animation.
import animate_lamp as lamp

source = lamp.original.astype(np.float32)
h, w = lamp.height, lamp.width
top = 190
height = h + top
shoulder = (475, 435+top)
neck = (685, 219+top)

def outline(points):
    return lamp.mask_polygon(points).astype(np.float32)/255

bracket = outline([
    (428,407),(437,386),(450,368),(464,356),(481,350),(500,346),(540,345),
    (552,350),(561,334),(574,330),(587,305),(590,294),(598,281),(613,265),
    (643,260),(669,277),(697,298),(739,334),(781,378),(824,398),(817,410),
    (802,431),(784,447),(766,458),(754,462),(734,465),(710,465),(683,462),
    (664,455),(648,443),(634,449),(632,465),(624,470),(605,472),(571,472),
    (546,470),(527,469),(508,462),(494,452),(475,449),(448,433)
])
head = outline([
    *lamp.head_outline[:36],
    (831,417),(790,415),(758,408),(737,397),(715,386),(696,373),
    (679,356),(662,337),(659,312),(653,291),(639,248)
])
head = cv2.erode(head,np.ones((9,9),np.uint8))
bracket = cv2.erode(bracket,np.ones((5,5),np.uint8))
ear = lamp.ear_alpha[...,0]
foreground_link = outline([
    (454,403),(470,400),(490,402),(507,411),(516,426),(514,445),
    (502,465),(491,485),(478,513),(467,539),(456,562),(446,578),
    (431,586),(410,585),(394,574),(388,561),(390,547),(401,520),
    (414,489),(426,457),(436,428),(443,414)
])
body = outline([
    (384,441),(400,435),(428,433),(455,432),(482,439),(505,454),
    (534,460),(596,462),(630,456),(664,456),(707,449),(717,474),
    (723,512),(728,556),(731,599),(729,635),(724,651),(710,659),
    (709,678),(739,679),(762,684),(785,696),(802,713),(813,733),
    (820,755),(825,776),(830,786),(829,807),(810,813),(779,820),
    (738,827),(690,833),(649,833),(606,830),(581,824),(582,843),
    (573,854),(549,862),(512,869),(472,874),(422,875),(380,872),
    (341,867),(311,859),(292,850),(282,840),(282,811),(287,801),
    (289,778),(292,756),(291,734),(299,708),(307,677),(315,640),
    (319,606),(326,567),(336,527),(349,493),(362,466),(374,450)
])

body_gap = outline([(483,685),(568,680),(557,717),(549,733),(518,719),(490,712)])
body *= 1-body_gap

def pad(array,mode='constant'):
    return np.pad(array,((top,0),(0,0))+(((0,0),) if array.ndim==3 else ()),mode=mode)

ys,xs = np.ogrid[:height,:w]
wash = np.exp(-.5*((xs-790)/780)**2-.5*((ys-395)/540)**2)
floor = np.exp(-.5*((ys-(849+top))/325)**2)
shadow = np.exp(-.5*((xs-560)/246)**2-.5*((ys-(868+top))/23)**2)
room = (np.array([211,198,192],dtype=np.float32)
        + wash[...,None]*np.array([29,30,30])
        + floor[...,None]*np.array([6,5,4])
        - shadow[...,None]*np.array([41,43,43])).astype(np.float32)
body = pad(body)
body_rgb = pad(source)*body[...,None]
room = room*(1-body[...,None])+body_rgb

neck_removal = cv2.dilate((head*255).astype(np.uint8),np.ones((7,7),np.uint8)).astype(np.float32)/255
yoke_alpha = np.maximum(bracket*(1-neck_removal),ear)
yoke_rgb = pad(source*yoke_alpha[...,None])
yoke_alpha = pad(yoke_alpha)
ear_rgb = pad(source*ear[...,None])
ear = pad(ear)
head_light = 1-lamp.light_mask*.47
head_rgb = pad(source*head[...,None]*head_light[...,None])
head = pad(head)
link_alpha = pad(foreground_link)
link_rgb = pad(source*foreground_link[...,None])

family = '/System/Library/Fonts/HelveticaNeue.ttc'
font = ImageFont.truetype(family, 24)
small_font = ImageFont.truetype(family, 19)
title_font = ImageFont.truetype(family, 31,index=1)
paper, ink, plum, mute = '#FBFAF9','#100F0D','#501445','#736B69'
video_width, video_height = 1280, 1100
photo_height = 1000

def warp(pixels, matrix):
    return cv2.warpAffine(pixels,matrix,(w,height),flags=cv2.INTER_LINEAR)

def over(bottom, top_rgb, alpha):
    return bottom*(1-alpha[...,None])+top_rgb

def smooth(i):
    i = max(0,min(1,i))
    return i*i*(3-2*i)

def pose_at(t):
    keyframes = [
        (0, 0, 0),(.65,0,0),(1.95,20,0),(2.6,20,0),(4.3,-15,0),
        (5,-15,0),(6.05,0,0),(6.65,0,0),(8.3,0,15),(9,0,15),
        (10.35,20,15),(11,20,15),(12.7,-15,15),(13.35,-15,15),
        (14.95,0,0),(15.5,0,0)
    ]
    for start, end in zip(keyframes,keyframes[1:]):
        if t <= end[0]:
            progress = smooth((t-start[0])/(end[0]-start[0]))
            return tuple(a+(b-a)*progress for a,b in zip(start[1:],end[1:]))
    return (0,0)

def frame(time):
    head_angle, shoulder_angle = pose_at(time)
    sm = cv2.getRotationMatrix2D(shoulder,shoulder_angle,1)
    hm = cv2.getRotationMatrix2D(neck,head_angle,1)
    hm = (np.vstack((sm,[0,0,1])) @ np.vstack((hm,[0,0,1])))[:2]
    result = over(room,warp(yoke_rgb,sm),warp(yoke_alpha,sm))
    result = over(result,warp(head_rgb,hm),warp(head,hm))
    result = over(result,warp(ear_rgb,sm),warp(ear,sm))
    result = over(result,link_rgb,link_alpha)
    pixels = cv2.resize(np.clip(result,0,255).astype('uint8'),(video_width,photo_height),interpolation=cv2.INTER_AREA)
    canvas = Image.new('RGB',(video_width,video_height),paper)
    canvas.paste(Image.fromarray(pixels),(0,0))
    pen = ImageDraw.Draw(canvas)
    pen.line([(0,photo_height),(video_width,photo_height)],fill='#DCD4CC',width=1)
    pen.text((34,photo_height+18),'Overlay lamp',font=title_font,fill=ink)
    pen.text((35,photo_height+57),'Proposed motion study',font=small_font,fill=mute)
    mode = 'Motorized head tilt' if time < 6.4 else ('Manual shoulder adjustment' if time < 9.25 else 'Combined positions')
    pen.text((1250,photo_height+19),mode,font=font,fill=plum,anchor='ra')
    pen.text((1250,photo_height+55),'35° head sweep   ·   15° shoulder sweep',font=small_font,fill=mute,anchor='ra')
    return canvas

if __name__ == '__main__':
    for time, name in [(2.3,'head-up'),(4.75,'head-down'),(8.7,'shoulder-raised'),(10.65,'combined'),(13.1,'combined-low')]:
        frame(time).save(f'work/range-{name}.jpg',quality=92)
    if '--stills' in sys.argv:
        sys.exit(0)
    rate = 24
    path = 'outputs/overlay-lamp-range-of-motion.mp4'
    command = ['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',
               f'{video_width}x{video_height}','-r',str(rate),'-i','-','-an',
               '-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart',path]
    with subprocess.Popen(command,stdin=subprocess.PIPE) as encoder:
        for index in range(372):
            encoder.stdin.write(frame(index/rate).tobytes())
        encoder.stdin.close()
        if encoder.wait():
            raise RuntimeError('Video encoding failed')
