"""Regenerate the project loops after build.py. Requires Pillow and FFmpeg."""
import math,shutil,subprocess
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageChops,GifImagePlugin

root=Path(__file__).resolve().parents[1]
A=root/'assets'; S=A/'source'; M=A/'motion'
ff=shutil.which('ffmpeg')
if not ff:
 import imageio_ffmpeg
 ff=imageio_ffmpeg.get_ffmpeg_exe()
def poster(n):return Image.open(A/'stills'/(n+'.png')).convert('RGB')
def ease(t):
 t=max(0,min(1,t));return t*t*(3-2*t)
def write(n,frames,colors=224):
 # One palette per loop. Disable error diffusion so still regions stay identical.
 first=next(frames)
 w,h=first.size
 filt=f'split[a][b];[a]palettegen=max_colors={colors}:reserve_transparent=1[p];[b][p]paletteuse=dither=none:diff_mode=rectangle'
 proc=subprocess.Popen([ff,'-v','error','-y','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{w}x{h}','-framerate','25','-i','-','-filter_complex',filt,'-loop','0',str(M/(n+'.gif'))],stdin=subprocess.PIPE)
 with proc.stdin as pipe:
  pipe.write(first.tobytes())
  for f in frames:pipe.write(f.tobytes())
 if proc.wait():raise RuntimeError(n)
 print(n,(M/(n+'.gif')).stat().st_size,flush=True)
def movie(path,w,h):
 data=subprocess.check_output([ff,'-v','error','-i',str(path),'-an','-vf',f'fps=25,scale={w}:{h}:flags=lanczos','-pix_fmt','rgb24','-f','rawvideo','-'])
 return [Image.frombytes('RGB',(w,h),data[i:i+w*h*3]) for i in range(0,len(data),w*h*3)]
def loop(seq,k,wide=False):
 # Wrap across the edit. The last sample leads directly into the next source frame.
 for i in range(k,len(seq)):
  frame=seq[i]
  j=i-len(seq)+k
  if j>=0:frame=Image.blend(frame,seq[j],ease(j/(k-1)))
  if wide:
   bg=poster('quest-wide');bg.paste(frame,(280,0));frame=bg
  yield frame
def internship():
 frames=movie(S/'intern-browse.mp4',576,324)
 write('intern',iter(frames),40)
 frames[0].save(A/'stills/intern.png',optimize=True)
 panel=Image.new('RGB',(840,324),'#202e30')
 pen=ImageDraw.Draw(panel)
 for t,y,sz,col,face in [('InternPrangon',48,33,'#f7f4eb','serif'),('Students',112,22,'#ffd0a3','bold'),('Find internships',146,21,'#f7f4eb','regular'),('Track applications',175,21,'#f7f4eb','regular'),('Employers',235,22,'#ffd0a3','bold'),('Review applicants',269,21,'#f7f4eb','regular')]:
  pen.text((20,y),t,col,ImageFont.truetype(str(root/'scripts/fonts'/(face+'.ttf')),sz),anchor='lm')
 def views():
  for idx,frame in enumerate(frames):
   bg=panel.copy();bg.paste(frame,(264,0))
   if idx==0:bg.save(A/'stills/intern-wide.png',optimize=True)
   yield bg
 write('intern-wide',views(),36)
def movies():
 game=movie(S/'quest-play.mp4',560,316)
 write('quest-wide',loop(game,10,True))
 write('quest',loop(game,10))
 internship()
if __name__=='__main__':movies()
# Keep photographs and labels still. Only the comparison rules and circuit
# indicators change luminance, with a continuous cyclic envelope.
def focus(n,boxes,background,accent,seconds=6):
 base=poster(n);colors=base.quantize(128).getpalette()[:384]
 colors+=[round(x+(y-x)*i/127) for i in range(128) for x,y in zip(background,accent)]
 pal=Image.new('P',(1,1));pal.putpalette(colors)
 static=base.quantize(palette=pal,dither=Image.Dither.NONE)
 static.paste(254,mask=Image.frombytes('L',base.size,static.tobytes()).point(lambda v:255 if v==255 else 0))
 frames=[]
 for i in range(seconds*25):
  f=static.copy()
  for j,box in enumerate(boxes):
   phase=i/(seconds*25)-j/len(boxes)
   strength=(.5+.5*math.cos(2*math.pi*phase))**2
   shade=128+round(126*strength)
   f.paste(shade,box)
   pen=ImageDraw.Draw(f)
   if n in ('bin','meter'):
    cx=105+j*210
    pen.ellipse((cx-6,355,cx+6,367),fill=shade)
   if n=='headlines':
    # A fine vertical guide follows the same column as the header.
    x=box[0]-6
    f.paste(shade,(x,70,x+3,404))
   if n=='mini':
    # Repeat the transcript line by line without blanking the whole terminal.
    y=36+44*j
    span=[751,650,552][j]
    f.paste(shade,(22,y+17,span,y+19))
  frames.append(f)
 # Encode only changed pixels. A transparent slot keeps the diagrams bit-stable.
 with (M/(n+'.gif')).open('wb') as stream:
  for chunk in GifImagePlugin.getheader(frames[0],info={'loop':0})[0]:stream.write(chunk)
  for idx,frame in enumerate(frames):
   offset=(0,0);opts={}
   if idx:
    delta=ImageChops.difference(Image.frombytes('L',frame.size,frame.tobytes()),Image.frombytes('L',frame.size,frames[idx-1].tobytes()))
    rect=delta.getbbox()
    assert rect is not None
    frame=frame.crop(rect);offset=rect[:2]
    frame.paste(255,mask=delta.crop(rect).point(lambda value:255 if value==0 else 0))
    opts['transparency']=255
   for chunk in GifImagePlugin.getdata(frame,offset=offset,duration=40,disposal=1,**opts):stream.write(chunk)
  stream.write(b';')
def graphics():
 light=(221,227,218);accent=(22,105,98)
 focus('headlines',[(247+195*k,55,399+195*k,60) for k in range(3)],light,accent)
 focus('students',[(11,y-14,16,y+38) for y in [106,194,282]],light,accent)
 for n in ['students-mobile','headlines-mobile']:
  focus(n,[(7,82+80*k,13,129+80*k) for k in range(3)],light,accent)
 for n in ['bin','meter']:
  focus(n,[(25+j*210,412,185+j*210,418) for j in range(4)],light,(173,73,33))
  boxes=[]
  for j in range(4):
   x=15+232*(j%2);y=795+61*(j//2)
   boxes.append((x,y,x+212,y+6))
  focus(n+'-mobile',boxes,(155,184,177),(173,73,33))
 focus('mini',[(6,19+i*44,12,52+i*44) for i in range(3)],(53,81,78),(255,193,141))
def workflow(mobile):
 from PIL import ImageOps
 ink='#202e30';cream='#f7f4eb';copper='#efab78'
 w,h=(520,390) if mobile else (840,316)
 x,y=(10,93) if mobile else (255,12)
 width,height=w-x-12,h-y-12
 base=Image.new('RGB',(w,h),ink);draw=ImageDraw.Draw(base)
 labels=['Reorder stock','Split checkout','Track delivery','Confirm receipt']
 boxes=[]
 for j,txt in enumerate(labels):
  a,b=((j%2)*252+21,(j//2)*42+21) if mobile else (31,62+j*64)
  draw.text((a,b),txt,cream,ImageFont.truetype(str(root/'scripts/fonts/bold.ttf'),22 if mobile else 23),anchor='lm')
  boxes.append((a,b+16,210 if mobile else 193))
 panels=[]
 for key in ['stock','cart','route','receipt']:
  panel=Image.new('RGB',(width,height),cream)
  pic=ImageOps.contain(Image.open(S/(key+'.jpg')).convert('RGB'),(width-12,height-16),Image.Resampling.LANCZOS)
  panel.paste(pic,((width-pic.width)//2,(height-pic.height)//2))
  if key=='route':
   ImageDraw.Draw(panel).text((12,height-21),'Map Â© OpenStreetMap contributors','#335a55',ImageFont.truetype(str(root/'scripts/fonts/regular.ttf'),14))
  panels.append(panel)
 # A wipe between discrete product captures, never a morph of screen contents.
 for k in range(200):
  j=k//50;t=k%50/50
  f=base.copy();draw=ImageDraw.Draw(f)
  f.paste(panels[j],(x,y))
  edge=round(width*ease((t-.80)/.20))
  if edge:
   f.paste(panels[(j+1)%4].crop((0,0,edge,height)),(x,y))
   draw.line((x+edge,y,x+edge,y+height-1),copper,2)
  for z,(a,b,length) in enumerate(boxes):
   draw.line((a,b,a+length,b),'#526260',3)
   u=((k/50-z+.1)%4)-.1
   if -.1<=u<1:
    left=round(length*ease((u-.79)/.21))
    right=round(length*ease((u+.1)/.90))
    if left<right:draw.line((a+left,b,a+right,b),copper,3)
  yield f
if __name__=='__main__':
 graphics()
 write('lenden',workflow(False))
 write('lenden-mobile',workflow(True))
