"""Render the wiki's source-based diagrams with Pillow: python render.py."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import math
OUT=Path(__file__).parent
INK='#20372f'; MUTED='#56695f'; GREEN='#e7efe9'; BLUE='#e7eef5'; GOLD='#f5ecd8'; LINE='#687e71'; BG='#fafbf8'
FONT='/System/Library/Fonts/Supplemental/Arial.ttf'
BOLD='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
def font(size,bold=False):return ImageFont.truetype(BOLD if bold else FONT,size)
def canvas(title,sub,h):
 im=Image.new('RGB',(1600,h),BG);d=ImageDraw.Draw(im)
 d.text((55,35),title,font=font(38,True),fill=INK);d.text((55,88),sub,font=font(21),fill=MUTED)
 return im,d
def box(d,x,y,w,h,title,body='',fill=GREEN):
 d.rounded_rectangle((x,y,x+w,y+h),radius=16,fill=fill,outline='#b4c4b9',width=2)
 d.text((x+22,y+18),title,font=font(25,True),fill=INK)
 for i,line in enumerate(body.split('\n')):d.text((x+22,y+55+i*29),line,font=font(21),fill=INK)
def edge(d,points,label=None,at=None,both=False):
 d.line(points,fill=LINE,width=3,joint='curve')
 def tip(a,b):
  angle=math.atan2(b[1]-a[1],b[0]-a[0]);n=13
  d.polygon([b,(b[0]-n*math.cos(angle-.45),b[1]-n*math.sin(angle-.45)),(b[0]-n*math.cos(angle+.45),b[1]-n*math.sin(angle+.45))],fill=LINE)
 tip(points[-2],points[-1])
 if both:tip(points[1],points[0])
 if label:
  x,y=at;bounds=d.textbbox((x,y),label,font=font(18));d.rectangle((bounds[0]-5,bounds[1]-4,bounds[2]+5,bounds[3]+4),fill=BG);d.text((x,y),label,font=font(18),fill=MUTED)
def footer(d,y,text):d.text((55,y),text,font=font(18),fill=MUTED)
im,d=canvas('DreamLog engine architecture','Data and control flow · source baseline 42da6a2 · SQLite schema v16',1000)
for x,t in [(65,'ON THE PHONE'),(620,'HTTPS BACKEND'),(1190,'GOOGLE CLOUD')]:d.text((x,145),t,font=font(20,True),fill=MUTED)
box(d,65,190,410,110,'On-device speech','Microphone → editable text')
box(d,65,370,410,125,'SwiftUI + observable models','Journal, notes, patterns, visuals\nNotice + account sign-in gate')
box(d,65,575,410,115,'APIClient','HTTPS + Bearer UUID\nJSON replies / SSE updates',BLUE)
box(d,65,790,410,115,'Local storage','SQLite drafts + account Keychain')
box(d,620,575,410,115,'Starlette / Granian','Resolve user; check ownership\nRoute record and AI requests',BLUE)
box(d,620,790,410,115,'SQLite','Sources, outputs, tasks, vectors\nNotes, tags, patterns, images')
box(d,620,350,410,125,'Persistent task worker','Organization, analysis, patterns\nNote titles and requested images')
box(d,1190,350,350,125,'Vertex AI','Text, embeddings, images\nBackend OAuth credentials',GOLD)
edge(d,[(270,300),(270,370)])
edge(d,[(270,495),(270,575)],both=True)
edge(d,[(475,635),(620,635)],'HTTPS',(491,599),True)
edge(d,[(65,435),(30,435),(30,845),(65,845)],both=True)
edge(d,[(825,690),(825,790)],'records',(840,730),True)
edge(d,[(1030,840),(1100,840),(1100,510),(920,510),(920,475)],'jobs / results',(1112,721),True)
edge(d,[(1030,410),(1190,410)],'AI requests',(1040,375),True)
edge(d,[(620,415),(545,415),(545,555),(475,600)],'task events',(484,495))
edge(d,[(1030,620),(1365,620),(1365,475)],'Search / discussion requests',(1080,635),True)
footer(d,952,'Source records save before background inference. Permission and revision checks protect every stored result.')
im.save(OUT/'engine.png')
im,d=canvas('From saved dream to AI result','Background processing preserves the original account even when inference fails.',750)
xs=[55,450,845,1240];w=305
for x,t,b in zip(xs,['Local draft','Authenticated save','Save + queue','Provider request'],['Keep writing on device','UUID + base revision','Commit source first','Use permitted context']):box(d,x,185,w,120,t,b)
for a,b in zip(xs,xs[1:]):edge(d,[(a+w,245),(b,245)])
for x,t,b in zip(xs,['Refresh the screen','Store derived output','Recheck source','Receive AI output'],['SSE task-change event','Attach to source revision','Owner, revision, permission','Text, vector or image']):box(d,x,440,w,120,t,b,BLUE)
edge(d,[(1392,305),(1392,440)])
for i in [3,2,1]:edge(d,[(xs[i],500),(xs[i-1]+w,500)])
box(d,280,625,1040,75,'Changed, excluded or deleted source → discard late result','',GOLD)
footer(d,716,'Failed source saves retain the draft. Image dispatch with an unknown result requires an explicit retry.')
im.save(OUT/'processing.png')
im,d=canvas('DreamLog navigation','Current screen relationships · source baseline 42da6a2',1130)
box(d,60,155,350,105,'Privacy notice','Acknowledge before entry',GOLD)
box(d,620,155,350,105,'Account sign-in','Email + password')
box(d,1190,155,350,105,'Home','Record + latest dream')
edge(d,[(970,207),(1190,207)],'sign in',(1020,174))
edge(d,[(410,207),(620,207)],'acknowledge',(447,174))
box(d,480,330,640,85,'Bottom navigation','',BLUE)
edge(d,[(1365,260),(1365,300),(795,300),(795,330)])
xs=[55,450,845,1240]
for x,t,b in zip(xs,['Journal','Pattern','Life notes','Settings'],['Browse, search, filter','List or Garden','Read, search, add notes','History, Profile, Privacy']):
 box(d,x,500,305,110,t,b)
 edge(d,[(800,415),(800,460),(x+152,460),(x+152,500)])
for x,t,b in zip(xs,['Dream detail','Pattern detail','Note editor','Delete journal'],['Text, tags, summary','Evidence, rename, split','Text, dates, photos','Confirm server deletion']):
 box(d,x,690,305,110,t,b,BLUE);edge(d,[(x+152,610),(x+152,690)])
box(d,55,880,700,115,'Dream detail actions','Edit / dictate · Analysis + source choices\nDiscussion · Visuals + preview')
edge(d,[(207,800),(207,880)])
box(d,845,880,700,115,'Contextual +','Life notes → new note · Pattern → new group\nOther destinations → new dream',GOLD)
footer(d,1050,'Back returns to the previous context. Confirmed whole-journal deletion returns to the first-launch notice.')
footer(d,1080,'Diagram summarizes navigation; it is not a screenshot or a new usability-test result.')
im.save(OUT/'navigation.png')
im,d=canvas('Scene image workflow','Creative output stays separate from the remembered dream.',600)
xs=[55,450,845,1240]
for x,t,b in zip(xs,['Saved dream','Review scene','Generate image','Saved result'],['Open Visuals','Edit prefilled dream text','Permission + revision check','Reopen at any time']):box(d,x,180,305,120,t,b)
for a,b in zip(xs,xs[1:]):edge(d,[(a+305,240),(b,240)])
box(d,450,420,420,105,'Set as dream preview','Reuse image; no new generation',BLUE)
box(d,1050,420,420,105,'Delete image','Confirm removal / cancel task',GOLD)
edge(d,[(1392,300),(1392,360),(660,360),(660,420)])
edge(d,[(1392,360),(1260,360),(1260,420)])
footer(d,561,'Generation failures retain the dream. An uncertain provider attempt is retried only after confirmation.')
im.save(OUT/'visuals.png')
