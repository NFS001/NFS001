"""Build the profile artwork offline with Python 3.10+ and Pillow 11+."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
import csv,math
root=Path(__file__).resolve().parents[1]
A=root/'assets'
S=A/'source'
P='#f7f4eb';I='#202e30';T='#166962';O='#ad4921';G='#dce2da';M='#496260'
@lru_cache(None)
def font(s,f):return ImageFont.truetype(str(root/'scripts/fonts'/(f+'.ttf')),s)
def page(h,w=840,b=P,grid=False):
 global im,d
 im=Image.new('RGB',(w,h),b);d=ImageDraw.Draw(im)
 if grid:
  for x in range(0,w,24):d.line((x,0,x,h),'#e9e8dd')
  for y in range(0,h,24):d.line((0,y,w,y),'#e9e8dd')
def text(x,y,t,s=22,c=I,f='bold',a='lm',limit=None):
 while limit and font(s,f).getlength(t)>limit:s-=1
 d.text((x,y),t,c,font(s,f),anchor=a)
def line(points,c=T,w=3):d.line(points,c,w,joint='curve')
def dot(x,y,r=5,c=T,fill=P):d.ellipse((x-r,y-r,x+r,y+r),fill,c,2)
def photo(n,x,y,w,h):
 a=Image.open(S/(n+'.jpg'));a.thumbnail((w,h),Image.Resampling.LANCZOS);im.paste(a,(x+(w-a.width)//2,y+(h-a.height)//2))
def still(n):im.save(A/'stills'/(n+'.png'),optimize=True)
def chip(x,y):
 d.rounded_rectangle((x-21,y-21,x+21,y+21),5,P,T,3)
 for i in [-12,0,12]:
  for s in [-1,1]:
   line((x+i,y+21*s,x+i,y+29*s),T,2);line((x+21*s,y+i,x+29*s,y+i),T,2)
 d.rectangle((x-9,y-9,x+9,y+9),T)
def graph(x,y):
 for j in [-1,0,1]:
  for k in [-1,1]:
   line((x-37,y+j*27,x,y+k*16,x+37,y),M,2)
 for a,b in [(-37,-27),(-37,0),(-37,27),(0,-16),(0,16),(37,0)]:dot(x+a,y+b,6,T,P)
def blocks(x,y):
 line((x-24,y,x,y,x,y-20,x+24,y-20),T,2);line((x,y,x,y+20,x+24,y+20),T,2)
 for a,b in [(-24,0),(24,-20),(24,20)]:d.rounded_rectangle((x+a-14,y+b-9,x+a+14,y+b+9),3,P,T,3)
def hero(m):
 w=540 if m else 900
 page(353 if m else 346,w,P,True)
 if m:
  text(25,51,'Nafis Uddin',47);text(23,118,'Chowdhury',65,T,'serif')
 else:
  text(34,72,'Nafis Uddin',67);text(424,75,'Chowdhury',84,T,'serif')
 text(27 if m else 38,176 if m else 157,'From circuits to software to intelligence',25 if m else 33,I,'bold',limit=w-54)
 text(27 if m else 38,215 if m else 199,'Final-year CSE student Â· BRAC University Â· Bangladesh',19 if m else 23,M,'regular',limit=w-50)
 y=289 if m else 272;x=w//2
 for delta in [-16,0,16]:
  line([(0,y+delta),(48,y+delta),(64,y+delta+16),(108,y+delta+16)],T,2)
 line([(116,y),(x-90,y),(x-65,y-20),(x-45,y-20),(x-30,y)],T,3)
 line([(x+38,y-20),(x+64,y-20),(x+84,y),(w-151,y)],T,3)
 line([(w-76,y),(w-48,y),(w-24,y-24),(w,y-24)],T,3)
 chip(113,y);blocks(x,y);graph(w-112,y)
 path=[(0,y-16),(48,y-16),(64,y),(x-90,y),(x-65,y-20),(x-45,y-20),(x-30,y),(x,y),(x,y-20),(x+64,y-20),(x+84,y),(w-149,y),(w-112,y-16),(w-75,y),(w-48,y),(w-24,y-24),(w,y-24)]

 signal('hero-mobile' if m else 'hero',path)
def export(name,base,paint,poster):
 from PIL import ImageColor
 bars=not name.startswith('hero')
 if bars:
  colors=base.quantize(112).getpalette()[:336]+[round(a+(b-a)*i/143) for i in range(144) for a,b in zip(ImageColor.getrgb(G),ImageColor.getrgb(O))]
 else:
  colors=base.quantize(160).getpalette()[:480]+[round(a+(b-a)*i/31) for bg in [P,T,I] for i in range(32) for a,b in zip(ImageColor.getrgb(bg),ImageColor.getrgb(O))]
 pal=Image.new('P',(1,1));pal.putpalette(colors)
 fixed=base.quantize(palette=pal,dither=Image.Dither.NONE)
 frames=[]
 for k in range(150):
  frame=fixed.copy() if bars else base.copy()
  paint(frame,k/150)
  if k==poster:frame.convert('RGB').save(A/'stills'/(name+'.png'),optimize=True)
  frames.append(frame if bars else frame.quantize(palette=pal,dither=Image.Dither.NONE))
 frames[0].save(A/'motion'/(name+'.gif'),palette=bytes(colors),save_all=True,append_images=frames[1:],duration=40,loop=0,optimize=False,disposal=1)

def ease(t):
 t=min(1,max(0,t))
 return t*t*(3-2*t)

def signal(name,path):
 import itertools,bisect
 arc=list(itertools.accumulate([math.dist(a,b) for a,b in zip(path,path[1:])],initial=0))
 def paint(frame,t):
  v=arc[-1]*(.018+.964*(.8*t+.2*ease(t)))
  j=bisect.bisect_right(arc,v)-1
  u=(v-arc[j])/(arc[j+1]-arc[j])
  x,y=[a+(b-a)*u for a,b in zip(path[j],path[j+1])]
  alpha=ease(min(t,1-t)/.095)
  left,top=int(x)-12,int(y)-12
  cx,cy=round((x-left)*8),round((y-top)*8)
  for r,color in [(8,P),(6,O)]:
   mask=Image.new('L',(192,192))
   ImageDraw.Draw(mask).ellipse((cx-8*r,cy-8*r,cx+8*r,cy+8*r),round(alpha*255))
   frame.paste(color,(left,top,left+24,top+24),mask.resize((24,24),Image.Resampling.LANCZOS))
 export(name,im,paint,74)

def milestones(m):
 name='journey-mobile' if m else 'journey'
 base=Image.open(A/'stills'/(name+'.png')).convert('RGB')
 boxes=[(115,63+k*65,451,67+k*65) if m else (20+168*k,149,148+168*k,153) for k in range(5)]
 for box in boxes:base.paste(G,box)
 def paint(f,t):
  for k,box in enumerate(boxes):
   width=box[2]-box[0]
   end=width*ease((t-k*.16)/.23)
   begin=width*ease((t-.787-.034*k)/.077)
   ramp=bytes(112+round(143*max(0,min(x+1,end)-max(x,begin))) for x in range(width))
   f.paste(Image.frombytes('P',(width,4),ramp*4),box)
 export(name,base,paint,115)

def example(m):
 page(293 if m else 148,500 if m else 840,P)
 stages=[('Buggy guard','i <= len(a)'),('Prediction','Index too high'),('Proposed fix','i < len(a)'),('Boundary test','i = len(a)')]
 boxes=[]
 for k,(title,value) in enumerate(stages):
  x,y=(25,37+k*71) if m else (18+208*k,42)
  text(x,y,title,21,M)
  text(247 if m else x,y if m else y+47,value,24,I,'bold',limit=230 if m else 185)
  boxes.append((x,y+26,x+448,y+31) if m else (x,117,x+174,123))
  if k!=3 and not m:
   line([(x+169,y),(x+190,y)],T,2);line([(x+183,y-6),(x+190,y),(x+183,y+6)],T,2)
 for box in boxes:im.paste(G,box)
 def paint(f,t):
  for k,box in enumerate(boxes):
   a=((1+math.cos(2*math.pi*(t-k/4)))/2)**4
   f.paste(112+round(143*a),box)
 export('research-mobile' if m else 'research',im,paint,75)
hero(False);hero(True)
def flow(n,items,icons):
 page(158);dx=840/len(items)
 line((dx/2,54,840-dx/2,54),'#a0b7ab',2)
 for k,(t,func) in enumerate(zip(items,icons)):
  x=int(dx*(k+.5));d.rectangle((x-44,12,x+44,90),P);func(x,54)
  for j,v in enumerate(t.split('/')):text(x,105+j*25,v,20,I,'bold','mm',dx-6)
 still(n)
def code(x,y):
 for k in (-1,1):line([(x+16*k,y-15),(x+31*k,y),(x+16*k,y+15)],T,4)
 line((x+6,y-20,x-6,y+20),O,4)
def lens(x,y):
 dot(x-6,y-6,20,T);line((x+9,y+9,x+26,y+26),O,5);line((x-17,y-6,x+4,y-6),T)
flow('journey',['Electronics/& logic','Code &/systems','Full-stack/apps','ML & NLP','LLM/research'],[chip,code,blocks,graph,lens])
# Highlight the optimum preprocessing column in the static comparison.
rows=list(csv.DictReader((S/'headlines.csv').open()))
k=1
page(426)
text(26,36,'Test accuracy',29,T,'serif')
for i,l in enumerate(['None','Optimum','Extreme']):
 x=249+i*195
 if i==k:d.rectangle((x-10,12,x+162,406),'#e0ebe4')
 text(x,36,l,22,T if i==k else M)
for j,row in enumerate(rows[:8]):
 y=85+j*42;text(27,y,row['model'],21)
 for i in range(3):
  v=float(rows[j+i*8]['accuracy']);x=249+i*195;c=O if (j,i)==(6,1) else T if i==k else M
  text(x,y-4,f'{v*100:.2f}%',20,c,'bold' if i==k or c==O else 'regular')
  line((x,y+13,x+144,y+13),'#cad4ce',4);line((x,y+13,x+144*v,y+13),c,5)
still('headlines')
page(376);text(25,35,'Test accuracy',26,T,'serif');text(424,35,'Logistic regression',26,T,'serif')
for j,(l,v) in enumerate([('Logistic regression',91.14),('Neural network',84.81),('KNN',63.29)]):
 y=106+j*88;text(25,y,l,21);text(374,y,str(v)+'%',22,O if j==0 else T,'bold','rm')
 line((25,y+28,374,y+28),G,9);line((25,y+28,25+349*v/100,y+28),O if j==0 else T,9)
photo('matrix',412,63,404,299);still('students')
page(356,840,'#f8f9fa');photo('home',0,0,840,356);still('intern')
im=Image.open(S/'quest.jpg').crop((1120,316,1680,632));still('quest')
for name,labels in [('bin',['Detect approach','Sense moisture','Tilt sorting flap','Check fill levels']),('meter',['Sense heat','Amplify voltage','Encode 4 bits','Display digits'])]:
 page(424)
 photo(name,12,12,396,332);photo(name+'-wiring',420,12,408,332)
 line((105,361,735,361),'#97b2a9',2)
 for j,l in enumerate(labels):
  x=105+j*210;dot(x,361,9,T,P);text(x,392,l,20,I,'bold','mm',202)
 still(name)
 # A portrait plate lets readers compare the real prototype with its schematic.
 page(880,480)
 text(18,27,'Prototype',28,T,'serif')
 photo(name,12,48,456,312)
 text(18,397,'Wiring diagram' if name=='bin' else 'Circuit diagram',28,T,'serif')
 line((18,375,462,375),G,2)
 photo(name+'-wiring',12,422,456,315)
 for j,l in enumerate(labels):
  x=15+232*(j%2);y=774+61*(j//2)
  text(x,y,l,24,I,'bold','lm',216)
  line((x,y+23,x+211,y+23),'#9ab9b1',5)
 still(name+'-mobile')
page(202,840,I)
for j,t in enumerate(['$ ./mkfs_builder --image fs.img --size-kib 512 --inodes 256','MiniVSFS filesystem image created successfully: fs.img','Total blocks: 128, Inodes: 256, Data blocks: 117','$']):
 text(22,36+44*j,t,22,'#ffcc9e' if j in (0,3) else P,'regular',limit=790)
still('mini')
# Reflow the two diagrams for readers on phones.
page(342,500)
line((53,32,53,306),'#74998f',2)
for k,(label,func) in enumerate(zip(['Electronics & digital logic','Programming & systems','Full-stack development','Applied ML & NLP','LLM interpretability'],[chip,code,blocks,graph,lens])):
 y=40+k*65;d.rectangle((12,y-29,95,y+29),P);func(53,y);text(115,y,label,24,T if k==4 else I)
still('journey-mobile')

for mob in [False,True]:
 milestones(mob)
 example(mob)
page(316,840,I)
for j,t in enumerate(['Reorder stock','Split checkout','Track delivery','Confirm receipt']):
 y=62+j*64;c='#ffd0a3' if j==1 else '#d4ded9'
 if j<3:line((29,y,29,y+64),'#759390',2)
 dot(29,y,7,c,O if j==1 else I);text(50,y,t,23,c,'bold' if j==1 else 'regular')
d.rectangle((255,12,827,303),P)
photo('cart',260,19,562,273)
still('lenden')

# Narrow charts keep the values legible without changing the common 0-100 scale.
def narrow_chart(title,entries,filename):
 page(324,480)
 text(24,39,title,32,T,'serif',limit=432)
 best=max(v for _,v in entries)
 for j,(name,v) in enumerate(entries):
  y=96+80*j
  ink=O if v==best else T
  text(24,y,name,25,I,'bold' if v==best else 'regular',limit=300)
  text(456,y,f'{v:.2f}%',26,ink,'bold','rm')
  line((24,y+28,456,y+28),G,9)
  line((24,y+28,24+432*v/100,y+28),ink,9)
 still(filename+'-mobile')
narrow_chart('BiLSTM accuracy by preprocessing',[(r['preprocessing'],float(r['accuracy'])*100) for r in rows if r['model']=='Bi-LSTM'],'headlines')
narrow_chart('Pass/fail test accuracy',[('Logistic regression',91.14),('Neural network',84.81),('KNN',63.29)],'students')

# Preserve native gameplay resolution and annotate the phone controls beside it.
game=Image.open(A/'stills'/'quest.png').convert('RGB')
page(316,840,I)
im.paste(game,(280,0))
text(24,52,'Touch controls',34,'#f7f4eb','serif',limit=233)
for j,(label,move) in enumerate([('Move','Drag the joystick'),('Aim','Swipe the screen')]):
 y=120+j*97
 text(24,y,label,23,'#ffd0a3')
 text(24,y+35,move,21,P,'regular',limit=230)
still('quest-wide')
