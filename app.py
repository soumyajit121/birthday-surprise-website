import os
import random
import tempfile

import cv2
import numpy as np
import streamlit as st
from PIL import Image, ImageDraw, ImageFont, ImageFilter

st.set_page_config(page_title="A Birthday Made of Memories", page_icon="🎂", layout="wide")

ROOT = os.path.dirname(__file__)
PHOTO_DIR = os.path.join(ROOT, "assets")
os.makedirs(PHOTO_DIR, exist_ok=True)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Poppins:wght@300;400;600;700&display=swap');
.stApp { background: radial-gradient(circle at 15% 10%, #38204f 0, #171020 38%, #090811 100%); color: #fff4fa; }
html, body, [class*="css"] { font-family: 'Poppins', sans-serif; }
h1, h2, h3 { font-family: 'DM Serif Display', serif !important; color: #ffe3f1 !important; }
.hero { text-align:center; padding: 5rem 1rem 4rem; border:1px solid #ffffff22; border-radius:28px; background:linear-gradient(135deg,#ffffff12,#d34b8b22); box-shadow:0 20px 80px #0008; }
.hero .eyebrow { letter-spacing:.35em; color:#ffb8d8; font-size:.8rem; }
.hero h1 { font-size:clamp(3rem,8vw,6rem); margin:.3rem 0; text-shadow:0 0 35px #ff70b5; }
.hero p { color:#f7cfe1; font-size:1.1rem; }
.memory { border:1px solid #ffffff24; border-radius:22px; padding:12px; background:#ffffff0b; }
.memory img { border-radius:16px; }
.wish { text-align:center; padding:2rem; border-radius:22px; background:linear-gradient(120deg,#7d315e66,#34245188); border:1px solid #ffc4e333; }
div.stButton > button { border-radius:999px; border:1px solid #ffb6d8; background:linear-gradient(90deg,#a93f78,#7144a4); color:white; font-weight:600; padding:.7rem 1.3rem; }
</style>
""", unsafe_allow_html=True)

photos = [
    os.path.join(PHOTO_DIR, filename)
    for filename in sorted(os.listdir(PHOTO_DIR))
    if filename.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))
]

with st.sidebar:
    st.markdown("## ✨ Personalize the surprise")
    name = st.text_input("Birthday person's name", "Someone Wonderful")
    sender = st.text_input("From", "With lots of love")
    message = st.text_area(
        "Birthday message",
        "May your year be filled with laughter, unexpected magic, beautiful adventures, and all the happiness your heart can hold.",
        height=120,
    )
    subtitle = st.text_input("Little subtitle", "A day made just for you")
    st.markdown("---")
    uploaded = st.file_uploader(
        "Add photos for this session",
        type=["jpg", "jpeg", "png", "webp"],
        accept_multiple_files=True,
    )

if uploaded:
    photos = []
    for index, file in enumerate(uploaded):
        image_path = os.path.join(tempfile.gettempdir(), f"birthday_{index}_{file.name}")
        with open(image_path, "wb") as output:
            output.write(file.getbuffer())
        photos.append(image_path)

st.markdown(
    f"""
    <div class="hero">
      <div class="eyebrow">✦ A LITTLE UNIVERSE OF MEMORIES ✦</div>
      <h1>Happy Birthday</h1>
      <h2>{name}</h2>
      <p>{subtitle}</p>
      <p>♡ &nbsp; ✧ &nbsp; ♡ &nbsp; ✧ &nbsp; ♡</p>
    </div>
    """,
    unsafe_allow_html=True,
)
st.write("")

st.markdown(
    f'<div class="wish"><h2>Today is all about you</h2><p>“{message}”</p><p>— {sender} 💗</p></div>',
    unsafe_allow_html=True,
)

button1, button2, button3 = st.columns(3)
with button1:
    open_surprise = st.button("🎁 Open your surprise", use_container_width=True)
with button2:
    read_letter = st.button("💌 Read your letter", use_container_width=True)
with button3:
    celebrate = st.button("🎉 Let it sparkle", use_container_width=True)

if open_surprise:
    st.balloons()
    st.success("Surprise! You deserve a year full of wonderful moments, new adventures and countless reasons to smile. 💖")
if read_letter:
    st.markdown(
        f"""
        <div class="wish">
        <h2>A little letter for {name}</h2>
        <p>Some people make ordinary moments feel special just by being themselves.
        Keep finding reasons to laugh, places that feel like home, and dreams that make
        you excited for tomorrow. May this new chapter be gentle, bright and full of magic.</p>
        <p>Always cheering for you,<br><b>{sender} 💗</b></p>
        </div>
        """,
        unsafe_allow_html=True,
    )
if celebrate:
    st.balloons()
    st.snow()

st.markdown("---")
st.markdown("## 01 / The memory lane")
st.caption("A gallery of little moments — every frame is part of the story.")

if photos:
    columns = st.columns(2)
    captions = [
        "A moment worth keeping ✨",
        "A little sparkle in the everyday 💜",
        "The magic is in the details 🌷",
        "A frame full of grace 💫",
        "Beautiful memories, beautifully kept 💖",
    ]
    for index, photo in enumerate(photos):
        with columns[index % 2]:
            st.image(photo, use_container_width=True)
            st.caption(captions[index % len(captions)])
else:
    st.info("Add the supplied photographs to the repository's assets/ folder, or upload them in the sidebar for this session.")

def load_font(size):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for candidate in candidates:
        if os.path.exists(candidate):
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()

def make_portrait_frame(source, words, headline, seconds, time_value, width=480, height=854):
    image = source.convert("RGB")
    image.thumbnail((width, height))
    base = Image.new("RGB", (width, height), (5, 4, 12))
    base.paste(image, ((width - image.width) // 2, (height - image.height) // 2))
    luminance = np.asarray(base.convert("L"))
    canvas = Image.new("RGBA", (width, height), (5, 4, 12, 255))
    draw = ImageDraw.Draw(canvas)
    font = load_font(8)
    tokens = (words.strip() or "HAPPY BIRTHDAY").split()
    glyphs = " .,:;i1tfLCG08@"
    for row in range(height // 11):
        for col in range(width // 7):
            px = min(width - 1, col * 7 + 3)
            py = min(height - 1, row * 11 + 5)
            light = int(luminance[py, px])
            glyph = glyphs[min(len(glyphs) - 1, light * len(glyphs) // 256)]
            token = tokens[(col + row * 3) % len(tokens)]
            text = token[:2] if light > 175 and (col + row) % 5 == 0 else glyph
            shade = (255, 195, 222, max(25, min(230, light * 9 // 10)))
            draw.text((col * 7, row * 11), text, font=font, fill=shade)

    glow = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(glow)
    band_y = int(height * (0.2 + 0.65 * ((time_value / max(seconds, 1)) % 1)))
    glow_draw.rectangle((0, band_y - 24, width, band_y + 24), fill=(255, 35, 125, 45))
    canvas = Image.alpha_composite(canvas, glow.filter(ImageFilter.GaussianBlur(18)))

    line_layer = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    line_draw = ImageDraw.Draw(line_layer)
    for y in range(0, height, 5):
        line_draw.line((0, y, width, y), fill=(0, 0, 0, 45), width=1)
    canvas = Image.alpha_composite(canvas, line_layer)

    reveal = max(0, min(1, (time_value / max(seconds, 1) - 0.58) / 0.22))
    if reveal:
        overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        overlay_draw = ImageDraw.Draw(overlay)
        title = (headline or "HAPPY BIRTHDAY").upper()
        title_font = load_font(27)
        while overlay_draw.textbbox((0, 0), title, font=title_font)[2] > width - 24 and title_font.size > 12:
            title_font = load_font(title_font.size - 2)
        bounds = overlay_draw.textbbox((0, 0), title, font=title_font)
        x = (width - (bounds[2] - bounds[0])) // 2
        overlay_draw.text((x, int(height * 0.79)), title, font=title_font, fill=(255, 225, 240, int(255 * reveal)), stroke_width=1, stroke_fill=(255, 50, 140, int(200 * reveal)))
        canvas = Image.alpha_composite(canvas, overlay)
    return canvas.convert("RGB")

st.markdown("---")
st.markdown("## 02 / The reel-inspired surprise")
st.caption("A moving text portrait with glowing pink light, scanlines, flicker and a final birthday message.")

if photos:
    selected = st.selectbox("Choose a photograph", range(len(photos)), format_func=lambda value: f"Memory {value + 1}")
    words = st.text_input("Words that form the portrait", "HAPPY BIRTHDAY • KEEP SHINING • YOU ARE MAGIC")
    headline = st.text_input("Final glowing message", "HAPPY BIRTHDAY")
    seconds = st.slider("Animation length (seconds)", 4, 12, 7)
    fps = st.select_slider("Smoothness", options=[8, 10, 12, 15], value=12)
    if st.button("✨ Create my cinematic portrait reel", type="primary"):
        source = Image.open(photos[selected]).convert("RGB")
        width, height = 480, 854
        temporary = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4")
        temporary.close()
        writer = cv2.VideoWriter(temporary.name, cv2.VideoWriter_fourcc(*"mp4v"), fps, (width, height))
        progress = st.progress(0)
        total_frames = seconds * fps
        for frame_number in range(total_frames):
            current_time = frame_number / fps
            frame = make_portrait_frame(source, words, headline, seconds, current_time, width, height)
            writer.write(cv2.cvtColor(np.asarray(frame), cv2.COLOR_RGB2BGR))
            if frame_number % max(1, total_frames // 30) == 0:
                progress.progress(min(1.0, (frame_number + 1) / total_frames))
        writer.release()
        with open(temporary.name, "rb") as video_file:
            video_bytes = video_file.read()
        os.unlink(temporary.name)
        st.success("Your birthday portrait reel is ready!")
        st.video(video_bytes)
        st.download_button("⬇️ Download the MP4 reel", video_bytes, file_name="birthday_portrait_reel.mp4", mime="video/mp4")

st.markdown("---")
st.markdown(
    f'<div class="wish"><h2>One last wish ✦</h2><p>The best is yet to come.</p><p>May your next chapter be brighter, kinder, and more magical than the last.</p><h3>✦ 🎂 ✦</h3></div>',
    unsafe_allow_html=True,
)
st.caption("A birthday page made with photographs, words, and a little bit of magic.")
