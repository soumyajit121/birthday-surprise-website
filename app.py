import os, math, random, tempfile
import streamlit as st
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
st.set_page_config(page_title="A Birthday Made of Memories", page_icon="🎂", layout="wide")
ROOT=os.path.dirname(__file__)
PHOTO_DIR=os.path.join(ROOT,"assets")
os.makedirs(PHOTO_DIR, exist_ok=True)
PHOTOS=[os.path.join(PHOTO_DIR,f) for f in sorted(os.listdir(PHOTO_DIR)) if f.lower().endswith((".jpg",".jpeg",".png",".webp"))]
if not PHOTOS:
    st.info("Add your photos to the assets/ folder in GitHub, or use the photo uploader below.")
    uploads=st.file_uploader("Upload birthday photos",type=["jpg","jpeg","png","webp"],accept_multiple_files=True)
    if uploads:
        PHOTOS=[]
        for i, upload in enumerate(uploads):
            path=os.path.join(tempfile.gettempdir(), f"birthday_upload_{i}_{upload.name}")
            with open(path,"wb") as out: out.write(upload.getbuffer())
            PHOTOS.append(path)
st.markdown("""
""",unsafe_allow_html=True)
with st.sidebar:
st.markdown("## ✨ Personalize the surprise")
name=st.text_input("Birthday person's name","Someone Wonderful")
sender=st.text_input("From","With lots of love")
message=st.text_area("Birthday message","May your year be filled with laughter, unexpected magic, beautiful adventures, and all the happiness your heart can hold.",height=120)
birthday=st.text_input("Date / little subtitle","A day made just for you")
st.markdown("---")
st.caption(f"{len(PHOTOS)} supplied photo memories are included.")
show_gallery=st.checkbox("Show the full photo gallery",True)
st.markdown(f"""
✦
✧
✦
{birthday}
Happy Birthday
A little universe made of memories, wishes, and beautiful surprises.
✧ ✦ ✧
""",unsafe_allow_html=True)
st.markdown(f"
Today is all about
{name}
",unsafe_allow_html=True)
st.markdown(f"
“{message}”
— {sender}
",unsafe_allow_html=True)
st.markdown("")
c1,c2,c3=st.columns(3)
with c1:
surprise=st.button("🎁 Open your surprise",use_container_width=True)
with c2:
letter=st.button("💌 Read a little letter",use_container_width=True)
with c3:
celebrate=st.button("🎉 Let it sparkle",use_container_width=True)
if surprise:
st.markdown("
🎂 ✨ 🎈
Your wish is special!
May the coming year surprise you with wonderful people, happy accidents, brave new beginnings and countless reasons to smile.
💖 🌷 💖
",unsafe_allow_html=True)
if letter:
st.markdown(f"
A note just for you
Dear {name},
Some people make ordinary moments feel special just by being themselves. I hope you keep finding reasons to laugh, places that feel like home, and dreams that make you excited for tomorrow. May this new chapter be gentle, bright and full of magic.
Always cheering for you,
{sender} 💗
",unsafe_allow_html=True)
if celebrate:
st.balloons()
st.snow()
st.markdown("---")
st.markdown("
01 / The memory lane
A gallery of little moments 📸
Ten photographs, one lovely story. Tap through and revisit every frame.
",unsafe_allow_html=True)
if show_gallery and PHOTOS:
captions=["A moment worth keeping ✨","A little sparkle in the everyday 💜","The magic is in the details 🌷","A frame full of grace 💫","A smile that brightens the room ☀️","Beautiful memories, beautifully kept 💖","A moment to revisit 🌼","Main-character energy 🎬","A day wrapped in color 🎨","And the story keeps going..."]
for start in range(0,len(PHOTOS),2):
cols=st.columns(2,gap="large")
for j,col in enumerate(cols):
i=start+j
if i{captions[i%len(captions)]}
",unsafe_allow_html=True)
st.markdown("---")
st.markdown("
02 / The reel-inspired surprise
A portrait made of a thousand wishes
Inspired by your reference reel: the portrait is rebuilt from tiny repeated words, then animated with a monochrome typewriter texture, glowing pink highlights, scanlines, flicker and cinematic glitch cuts.
",unsafe_allow_html=True)
if PHOTOS:
colA,colB=st.columns([1,1])
with colA:
selected=st.selectbox("Choose a photo for the animated portrait",range(len(PHOTOS)),format_func=lambda i:f"Memory {i+1}")
phrase=st.text_input("Words forming the portrait","HAPPY BIRTHDAY • KEEP SHINING • YOU ARE MAGIC")
subline=st.text_input("Main glowing message","HAPPY BIRTHDAY")
seconds=st.slider("Animation length",4,12,7)
fps=st.select_slider("Animation smoothness",[8,10,12,15],value=12)
density=st.slider("Text detail",35,100,75)
make=st.button("✨ Create my cinematic portrait reel",type="primary",use_container_width=True)
with colB:
st.markdown("
What the reel will look like
Black-and-white portrait built from repeated text
Small words form the face and hair
Pink/red glowing highlight sweep
Flickering scanlines and horizontal glitch shifts
Large birthday message reveal at the end
Your original photographs remain unchanged in the gallery.
",unsafe_allow_html=True)
def getfont(size):
candidates=["/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf","/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
for fp in candidates:
if os.path.exists(fp):
return ImageFont.truetype(fp,size)
return ImageFont.load_default()
def text_portrait(src, words, headline, t, intensity=75, width=480, height=854):
im=src.convert("RGB")
im.thumbnail((width,height))
canvas=Image.new("RGB",(width,height),(5,5,9))
# cover fit
bg=Image.new("RGB",(width,height),(5,5,9))
x=(width-im.width)//2; y=(height-im.height)//2
bg.paste(im,(x,y))
gray=np.asarray(bg.convert("L")).astype(np.float32)
# small text cells, luminance chooses glyph brightness
cell_w=7; cell_h=11
chars=" .,:;i1tfLCG08@"
tokens=(words.strip() or "HAPPY BIRTHDAY").replace("\n"," ").split()
if not tokens: tokens=["HAPPY","BIRTHDAY"]
d=ImageDraw.Draw(canvas)
font=getfont(8)
cols=width//cell_w
rows=height//cell_h
for ry in range(rows):
y0=ry*cell_h
for cx in range(cols):
x0=cx*cell_w
lum=float(gray[min(height-1,y0+cell_h//2),min(width-1,x0+cell_w//2)])
ci=int(np.clip(lum/255*(len(chars)-1),0,len(chars)-1))
token=tokens[(cx+ry*3)%len(tokens)]
ch=chars[ci]
# alternate glyph and tiny word fragments for reel-like code texture
if ci>7 and (cx+ry)%5==0:
txt=token[:2]
else:
txt=ch
alpha=int(np.clip((lum/255)*intensity*2.5,18,220))
tint=(255,210,225) if lum>175 else (205,195,205)
d.text((x0,y0),txt,font=font,fill=(*tint,alpha))
canvas=canvas.convert("RGBA")
# red-pink light sweep across face
glow=Image.new("RGBA",(width,height),(0,0,0,0))
gd=ImageDraw.Draw(glow)
band=int(height*(.25+.48*((t/ max(.1,seconds))%1)))
gd.rectangle((0,band-32,width,band+32),fill=(255,35,105,32))
glow=glow.filter(ImageFilter.GaussianBlur(20))
canvas=Image.alpha_composite(canvas,glow)
# fine scanlines
lines=Image.new("RGBA",(width,height),(0,0,0,0)); ld=ImageDraw.Draw(lines)
for yy in range(0,height,4):
ld.line((0,yy,width,yy),fill=(0,0,0,55),width=1)
canvas=Image.alpha_composite(canvas,lines)
# occasional horizontal signal tear
if int(t*7)%4==1:
arr=np.asarray(canvas).copy()
rng=random.Random(int(t*1000)+8)
for _ in range(3):
yy=rng.randrange(0,height-8); shift=rng.randrange(-18,19)
arr[yy:yy+5]=np.roll(arr[yy:yy+5],shift,axis=1)
canvas=Image.fromarray(arr)
# glowing headline reveal
reveal=max(0,min(1,(t/max(.1,seconds)-.58)/.22))
if reveal>0:
overlay=Image.new("RGBA",(width,height),(0,0,0,0))
od=ImageDraw.Draw(overlay)
f=getfont(28)
title=(headline or "HAPPY BIRTHDAY").upper()
# scale headline to fit
while od.textbbox((0,0),title,font=f)[2]>width-28 and f.size>12:
f=getfont(f.size-2)
box=od.textbbox((0,0),title,font=f)
tw=box[2]-box[0]
xx=(width-tw)//2; yy=int(height*.78)
od.text((xx+2,yy+2),title,font=f,fill=(255,30,110,int(160*reveal)),stroke_width=2,stroke_fill=(255,40,120,int(120*reveal)))
od.text((xx,yy),title,font=f,fill=(255,225,238,int(255*reveal)))
canvas=Image.alpha_composite(canvas,overlay)
return canvas.convert("RGB")
if make:
source=Image.open(PHOTOS[selected]).convert("RGB")
W,H=480,854
tmp=tempfile.NamedTemporaryFile(delete=False,suffix=".mp4"); tmp.close()
writer=cv2.VideoWriter(tmp.name,cv2.VideoWriter_fourcc(*"mp4v"),fps,(W,H))
total=seconds*fps
progress=st.progress(0)
for frame_no in range(total):
t=frame_no/fps
fr=text_portrait(source,phrase,subline,t,density,W,H)
writer.write(cv2.cvtColor(np.asarray(fr),cv2.COLOR_RGB2BGR))
if frame_no%max(1,total//30)==0:
progress.progress(min(1,(frame_no+1)/total))
writer.release()
with open(tmp.name,"rb") as f:
video_bytes=f.read()
os.unlink(tmp.name)
st.success("Your reel-inspired birthday portrait is ready!")
st.video(video_bytes)
st.download_button("⬇️ Download the birthday portrait reel (MP4)",video_bytes,file_name="birthday_portrait_reel.mp4",mime="video/mp4",use_container_width=True)
st.markdown("""
One last wish
The best is yet to come.
May your next chapter be brighter, kinder, and more magical than the last.
✦ 🎂 ✦
""",unsafe_allow_html=True)
st.caption("A birthday page made with photographs, words, and a little bit of magic.")