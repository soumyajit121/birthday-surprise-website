import os, random, tempfile, zipfile
import imageio.v2 as imageio
import numpy as np
import streamlit as st
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

st.set_page_config(page_title="A Birthday Made of Memories", page_icon="🎂", layout="wide")
ROOT = os.path.dirname(__file__)
ASSET_DIR = os.path.join(ROOT, "assets")
PACK_PATH = os.path.join(ASSET_DIR, "photo_pack.zip")
PACK_DIR = os.path.join(tempfile.gettempdir(), "birthday_surprise_photo_cache")
if os.path.isfile(PACK_PATH):
    os.makedirs(PACK_DIR, exist_ok=True)
    try:
        with zipfile.ZipFile(PACK_PATH) as pack:
            pack.extractall(PACK_DIR)
    except Exception:
        pass
LOCAL_PHOTOS = [os.path.join(ASSET_DIR, f) for f in sorted(os.listdir(ASSET_DIR)) if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))] if os.path.isdir(ASSET_DIR) else []
PHOTO_DIR = ASSET_DIR if LOCAL_PHOTOS else (PACK_DIR if os.path.isdir(PACK_DIR) and os.listdir(PACK_DIR) else ASSET_DIR)
ASSET_PHOTOS = LOCAL_PHOTOS or ([os.path.join(PHOTO_DIR, f) for f in sorted(os.listdir(PHOTO_DIR)) if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))] if os.path.isdir(PHOTO_DIR) else [])

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;700&family=Playfair+Display:wght@500;600;700&display=swap');
.stApp{background:radial-gradient(ellipse at 50% 0%,#382039 0%,#15101e 46%,#08070d 100%);color:#fff4f7}
.block-container{padding-top:1.2rem;max-width:1180px}
h1,h2,h3{font-family:'Playfair Display',serif!important;color:#fff0f5}
p,label{font-family:'DM Sans',sans-serif}
.hero{position:relative;text-align:center;padding:3.8rem 1rem;border:1px solid #ffffff25;border-radius:28px;background:linear-gradient(135deg,#2b1732ef,#120e20ee);box-shadow:0 20px 80px #0008;margin-bottom:1.5rem;overflow:hidden}
.eyebrow{letter-spacing:.3em;text-transform:uppercase;color:#f6d78b;font-size:.72rem}
.hero h1{font-size:clamp(2.7rem,7vw,5.7rem);line-height:1.05;margin:.7rem 0;background:linear-gradient(90deg,#fff,#ffd7e5,#f6d78b);-webkit-background-clip:text;color:transparent}
.hero p{color:#ead7e4;max-width:680px;margin:auto}.spark{position:absolute;color:#f6d78b;animation:twinkle 2s infinite alternate}
@keyframes twinkle{to{opacity:.18;transform:scale(.65)}}
.note{background:linear-gradient(135deg,#261b2c,#15101e);border:1px solid #ffffff25;border-radius:22px;padding:1.5rem;color:#f8e9f0}
.section{color:#f6d78b;letter-spacing:.24em;text-transform:uppercase;font-size:.72rem}
div[data-testid="stImage"] img{border-radius:17px;border:1px solid #ffffff22}
.stButton>button,.stDownloadButton>button{border-radius:999px;border:1px solid #ffb6cb66;background:linear-gradient(90deg,#a63e70,#71458d);color:white;font-weight:600}
</style>""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## ✨ Personalize the surprise")
    name = st.text_input("Birthday person's name", "Someone Wonderful")
    sender = st.text_input("From", "With lots of love")
    message = st.text_area("Birthday message", "May your year be filled with laughter, beautiful adventures, and all the happiness your heart can hold.", height=120)
    date_line = st.text_input("Date / little subtitle", "A day made just for you")
    show_gallery = st.checkbox("Show the photo gallery", True)

st.markdown("""<div class="hero"><span class="spark" style="top:14%;left:12%;font-size:25px">✦</span><span class="spark" style="top:22%;right:13%;font-size:20px">✧</span><div class="eyebrow">A little celebration for</div><h1>Happy Birthday</h1><p>Memories, cinematic typography, glowing words and a little birthday magic.</p><div style="margin-top:1.5rem;color:#f6d78b;letter-spacing:.4em">✧ ✦ ✧</div></div>""", unsafe_allow_html=True)
st.markdown("<div style='text-align:center;color:#f6d78b;letter-spacing:.2em;text-transform:uppercase;font-size:.75rem'>{}</div><h2 style='text-align:center;font-size:2.7rem'>{}</h2>".format(date_line, name), unsafe_allow_html=True)
st.markdown("<div class='note' style='text-align:center;font-size:1.08rem;line-height:1.8'>“{}”<br><span style='color:#f6d78b;font-size:.9rem'>— {}</span></div>".format(message, sender), unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)
with c1: surprise = st.button("🎁 Open your surprise", use_container_width=True)
with c2: letter = st.button("💌 Read a little letter", use_container_width=True)
with c3: celebrate = st.button("🎉 Let it sparkle", use_container_width=True)
if surprise:
    st.markdown("<div class='note' style='text-align:center'><div style='font-size:3rem'>🎂 ✨ 🎈</div><h2>Your wish is special!</h2><p>May this year bring new adventures, kind people and countless reasons to smile.</p>💖 🌷 💖</div>", unsafe_allow_html=True)
if letter:
    st.markdown("<div class='note'><div class='eyebrow'>A note just for you</div><h2>Dear {},</h2><p style='line-height:1.9'>Some people make ordinary moments feel special just by being themselves. May this new chapter be gentle, bright and full of magic.</p><p style='color:#f6d78b'>Always cheering for you,<br>{} 💗</p></div>".format(name, sender), unsafe_allow_html=True)
if celebrate:
    st.balloons(); st.snow()

st.markdown("---")
st.markdown("<div class='section'>01 / The memory lane</div><h2 style='font-size:2.5rem'>A gallery of little moments 📸</h2>", unsafe_allow_html=True)
st.caption("{} photo(s) are already in the repository. Upload photos below to use them in the gallery and reel.".format(len(ASSET_PHOTOS)))
uploads = st.file_uploader("Upload birthday photos (select one or more)", type=["jpg", "jpeg", "png", "webp"], accept_multiple_files=True)
photos = []
if uploads:
    for u in uploads:
        try: photos.append((u.name, Image.open(u).convert("RGB")))
        except Exception: st.warning("Could not open {}. Please use JPG or PNG.".format(u.name))
else:
    for p in ASSET_PHOTOS:
        try: photos.append((os.path.basename(p), Image.open(p).convert("RGB")))
        except Exception: pass
if show_gallery and photos:
    for start in range(0, len(photos), 2):
        cols = st.columns(2, gap="large")
        for j, col in enumerate(cols):
            idx = start + j
            if idx < len(photos):
                with col:
                    st.image(photos[idx][1], use_container_width=True)
                    st.caption("Memory {} · {}".format(idx + 1, photos[idx][0]))

st.markdown("---")
st.markdown("<div class='section'>02 / The reel recreation</div><h2 style='font-size:2.5rem'>Your portrait, rebuilt from moving words</h2>", unsafe_allow_html=True)
st.markdown("This recreates the reference reel's visual language: oversized opening typography, dense text rows forming your portrait, a monochrome reveal, pink light sweeps, scanlines, horizontal glitches and a final title reveal.")

if not photos:
    st.warning("The repository's assets folder is empty. Upload at least one photo above; the reel controls will appear here automatically.")
else:
    left, right = st.columns([1, 1], gap="large")
    with left:
        pick = st.selectbox("Choose the portrait photo", range(len(photos)), format_func=lambda i: "Memory {} — {}".format(i + 1, photos[i][0]))
        words = st.text_input("Words repeated across the portrait", "HAPPY BIRTHDAY • KEEP SHINING • YOU ARE MAGIC")
        headline = st.text_input("Large title revealed in the reel", "HAPPY BIRTHDAY " + name.upper())
        duration = st.slider("Reel duration (seconds)", 5, 15, 9)
        fps = st.select_slider("Frame rate", options=[8, 10, 12, 15], value=12)
        render = st.button("🎬 Create the reel-style birthday video", type="primary", use_container_width=True)
    with right:
        st.markdown("<div class='note'><b>Effects in the video</b><ul><li>Large white and pink opening words</li><li>Portrait built from a dense text mosaic</li><li>Monochrome face reveal and animated light sweep</li><li>Glitch cuts and horizontal scanlines</li><li>Glowing birthday headline at the end</li></ul></div>", unsafe_allow_html=True)

    def font(size, bold=False):
        names = ["DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf"] if bold else ["DejaVuSansMono.ttf", "LiberationMono-Regular.ttf"]
        dirs = ["/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/truetype/liberation2/"]
        for directory in dirs:
            for filename in names:
                path = os.path.join(directory, filename)
                if os.path.exists(path):
                    try: return ImageFont.truetype(path, size)
                    except OSError: pass
        return ImageFont.load_default()

    def text_mosaic(source, phrase, w=360, h=640):
        fitted = ImageOps.fit(source.convert("RGB"), (w, h), method=Image.Resampling.LANCZOS, centering=(0.5, 0.42))
        gray = np.asarray(ImageOps.autocontrast(fitted.convert("L")))
        canvas = Image.new("RGB", (w, h), (3, 3, 6))
        draw = ImageDraw.Draw(canvas)
        f = font(8)
        chars = " .,:;i1tfLCG08@"
        tokens = [x for x in (phrase or "HAPPY BIRTHDAY").replace("•", " ").split() if x] or ["HAPPY", "BIRTHDAY"]
        cw, ch = 7, 9
        for row in range(h // ch):
            for col in range(w // cw):
                lum = int(gray[row * ch + ch // 2, col * cw + cw // 2])
                token = tokens[(col + row * 2) % len(tokens)]
                idx = int(lum / 255 * (len(chars) - 1))
                mark = chars[idx]
                if (row + col) % 11 == 0:
                    mark = token[:2]
                brightness = max(24, min(255, int(lum * 1.12)))
                color = (brightness, int(brightness * 0.82), int(brightness * 0.92))
                draw.text((col * cw, row * ch), mark, font=f, fill=color)
        # A faint photo layer keeps facial detail legible through the moving text.
        canvas = Image.blend(canvas, fitted, 0.20)
        return canvas.filter(ImageFilter.GaussianBlur(0.10))
    def render_frame(base, t, seconds, title):
        w, h = base.size
        frame = base.copy()
        intro = max(0.0, 1.0 - t / 1.7)
        if intro > 0:
            frame = Image.blend(frame, Image.new("RGB", (w, h), (0, 0, 0)), 0.48 * intro)
            layer = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
            f = font(38, True); parts = (title or "HAPPY BIRTHDAY").upper().split()
            lines = [" ".join(parts[:2]), " ".join(parts[2:])]
            y = int(h * 0.34)
            for line in lines:
                if line:
                    while d.textbbox((0, 0), line, font=f)[2] > w - 22 and f.size > 18: f = font(f.size - 2, True)
                    box = d.textbbox((0, 0), line, font=f); x = (w - (box[2] - box[0])) // 2
                    d.text((x + 2, y + 3), line, font=f, fill=(255, 30, 115, int(200 * intro)))
                    d.text((x, y), line, font=f, fill=(255, 239, 247, int(255 * intro))); y += 51
            frame = Image.alpha_composite(frame.convert("RGBA"), layer).convert("RGB")
        sweep_y = int((0.15 + 0.72 * ((t / max(seconds, 0.1)) % 1.0)) * h)
        glow = Image.new("RGBA", (w, h), (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
        gd.rectangle((0, sweep_y - 23, w, sweep_y + 23), fill=(255, 30, 105, 58))
        frame = Image.alpha_composite(frame.convert("RGBA"), glow.filter(ImageFilter.GaussianBlur(16))).convert("RGB")
        lines = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ld = ImageDraw.Draw(lines)
        for y in range(0, h, 4): ld.line((0, y, w, y), fill=(0, 0, 0, 48), width=1)
        arr = np.asarray(Image.alpha_composite(frame.convert("RGBA"), lines).convert("RGB")).copy()
        if int(t * 8) % 3 == 1:
            rng = random.Random(int(t * 1000) + 19)
            for _ in range(4):
                y = rng.randrange(0, h - 6); arr[y:y+5] = np.roll(arr[y:y+5], rng.randrange(-22, 23), axis=1)
        frame = Image.fromarray(arr)
        reveal = max(0.0, min(1.0, (t / max(seconds, 0.1) - 0.72) / 0.16))
        if reveal:
            layer = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
            f = font(25, True); text = (title or "HAPPY BIRTHDAY").upper()
            while d.textbbox((0, 0), text, font=f)[2] > w - 20 and f.size > 12: f = font(f.size - 1, True)
            box = d.textbbox((0, 0), text, font=f); x = (w - (box[2] - box[0])) // 2; y = int(h * 0.82)
            d.text((x + 2, y + 2), text, font=f, fill=(255, 24, 112, int(190 * reveal)))
            d.text((x, y), text, font=f, fill=(255, 235, 245, int(255 * reveal)))
            frame = Image.alpha_composite(frame.convert("RGBA"), layer).convert("RGB")
        return np.asarray(frame)

    if render:
        base = text_mosaic(photos[pick][1], words)
        st.image(base, caption="Portrait preview — your photo reconstructed from tiny text", width=250)
        bar = st.progress(0, text="Rendering the animated portrait…")
        out = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name
        try:
            with imageio.get_writer(out, fps=fps, codec="libx264", quality=8, pixelformat="yuv420p", macro_block_size=None) as writer:
                count = duration * fps
                for i in range(count):
                    writer.append_data(render_frame(base, i / fps, duration, headline))
                    if i % max(1, count // 35) == 0: bar.progress(min(1.0, (i + 1) / count), text="Rendering… {}%".format(int((i + 1) / count * 100)))
            with open(out, "rb") as f: video = f.read()
            bar.empty(); st.success("Your vertical reel-style birthday video is ready!")
            st.video(video)
            st.download_button("⬇️ Download birthday reel (MP4)", video, file_name="birthday_reel.mp4", mime="video/mp4", use_container_width=True)
        except Exception as exc:
            st.error("Video rendering failed: {}".format(exc))
        finally:
            try: os.remove(out)
            except OSError: pass

st.markdown("""<div class="hero" style="padding:2.8rem 1rem;margin-top:2rem"><div class="eyebrow">One last wish</div><h1 style="font-size:clamp(2rem,5vw,3.5rem)">The best is yet to come.</h1><p>May your next chapter be brighter, kinder and more magical than the last.</p><div style="font-size:1.8rem;margin-top:1rem">✦ 🎂 ✦</div></div>""", unsafe_allow_html=True)
st.caption("A birthday page made with photographs, words and a little bit of magic.")
