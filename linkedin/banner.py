from PIL import Image, ImageDraw, ImageFont
import sys
W,H=1200,627
R='/home/radu/go/gossms/'
B='/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf'
Rg='/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf'
M='/usr/share/fonts/truetype/noto/NotoSansMono-Bold.ttf'
f=lambda p,s:ImageFont.truetype(p,s)
# full-bleed background: activity monitor, scaled to cover, darkened toward the text side
shot=Image.open(R+'docs/release/store/04_activity_monitor.png').convert('RGB')
sw,sh=shot.size
s=max(W/sw,H/sh)
shot=shot.resize((round(sw*s),round(sh*s)),Image.LANCZOS)
y0=(shot.height-H)//2
img=shot.crop((0,y0,W,y0+H))
ov=Image.new('RGB',(W,H),(8,18,36))
mask=Image.new('L',(W,H))
mp=mask.load()
for x in range(W):
    t=x/W
    a=int(255*(0.35+0.57*min(1,max(0,(t-0.25)/0.35))))
    for y in range(H): mp[x,y]=a
img=Image.composite(ov,img,mask)
d=ImageDraw.Draw(img)
ic=Image.open(R+'docs/ico/win/gossms-256.png').convert('RGBA').resize((120,120))
img.paste(ic,(1040,32),ic)
def right(txt,y,font,fill):
    w=d.textlength(txt,font=font); d.text((1140-w,y),txt,font=font,fill=fill)
go,ssms=f(B,92),f(B,92)
wS=d.textlength('SSMS',font=ssms); wg=d.textlength('go',font=go)
x0=1140-wS-wg
d.text((x0,168),'go',font=go,fill=(88,166,255)); d.text((x0+wg,168),'SSMS',font=ssms,fill='white')
right('v1.0.0',282,f(B,26),(235,240,250))
def pill(txt,y,col,fg):
    fo=f(B,26); w=d.textlength(txt,font=fo)+48
    d.rounded_rectangle((1140-w,y,1140,y+52),26,fill=col)
    d.text((1140-w+24,y+9),txt,font=fo,fill=fg)
pill('Now in the Microsoft Store',340,(0,120,212),'white')
pill('Microsoft Fabric Data Warehouse',404,(46,204,113),(6,30,18))
right('macOS  ·  Linux  ·  Windows',486,f(B,28),'white')
right('SQL Server management, right in your terminal.',528,f(Rg,24),(200,210,225))
right('github.com/radix29/gossms',572,f(M,22),(190,200,215))
img.save(sys.argv[1])
