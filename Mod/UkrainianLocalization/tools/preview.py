import re,sys,os
from PIL import Image
def load(fnt):
    t=open(fnt,encoding="utf-8").read().replace("\r","")
    page=re.search(r'file="([^"]+)"',t).group(1)
    img=Image.open(os.path.join(os.path.dirname(fnt),page)).convert("RGBA")
    ch={}
    for m in re.finditer(r"^char id=(\d+)\s+x=(\d+)\s+y=(\d+)\s+width=(\d+)\s+height=(\d+)\s+xoffset=(-?\d+)\s+yoffset=(-?\d+)\s+xadvance=(-?\d+)",t,re.M):
        ch[int(m[1])]=tuple(map(int,m.groups()[1:]))
    lh=int(re.search(r"lineHeight=(\d+)",t)[1]); return img,ch,lh
def render(fnt,text,scale=3):
    img,ch,lh=load(fnt); W=sum(ch.get(ord(c),(0,0,0,0,0,0,6))[6] for c in text)+10
    out=Image.new("RGBA",(W,lh+8),(20,25,40,255)); x=4
    for c in text:
        if ord(c) not in ch: x+=6; continue
        gx,gy,w,h,xo,yo,adv=ch[ord(c)]
        g=img.crop((gx,gy,gx+w,gy+h)); a=g.split()[3]
        out.paste((140,220,255,255),(x+xo,4+yo),a); x+=adv
    return out.resize((out.width*scale,out.height*scale),Image.NEAREST)
if __name__=="__main__":
    d="graphics/fonts/"; T="Привіт, Всесвіте! Їжак Єнот Ґанок — Hegemony 0123"
    names=["orbitron24aabold","orbitron12","orbitron16","insignia25LTaa","insignia16","victor12","victor14","uni12","small_fonts8"]
    ims=[render(d+n+".fnt",T,2) for n in names]
    H=sum(i.height for i in ims); W=max(i.width for i in ims)
    s=Image.new("RGBA",(W,H),(20,25,40,255)); y=0
    for i in ims: s.paste(i,(0,y)); y+=i.height
    s.save("/tmp/preview.png")
