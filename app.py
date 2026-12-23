"""Full-screen autoplay cinematic birthday microsite."""
from __future__ import annotations

import base64
import gzip
import io
import json
import zipfile
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="A Little Universe for You ✦",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed",
)

ROOT = Path(__file__).parent
ASSET_DIR = ROOT / "assets"
BIRTHDAY_NAME = "YOU"
SENDER_LINE = "Made with a little extra magic"
OPENING_LINE = "Some people make the world feel brighter."


def load_photos() -> list[dict[str, str]]:
    """Load original memories first, then rebuild the committed ZIP archive."""
    photos: list[dict[str, str]] = []
    if ASSET_DIR.exists():
        for path in sorted(ASSET_DIR.iterdir()):
            if path.suffix.lower() not in {".jpg", ".jpeg", ".png", ".webp"}:
                continue
            ext = path.suffix.lower()
            mime = "image/webp" if ext == ".webp" else "image/png" if ext == ".png" else "image/jpeg"
            photos.append({
                "name": path.stem,
                "src": "data:{};base64,".format(mime) + base64.b64encode(path.read_bytes()).decode("ascii"),
            })
    if photos:
        return photos

    parts = sorted(ASSET_DIR.glob("photo_pack.b64.*")) if ASSET_DIR.exists() else []
    if not parts:
        return []
    encoded = "".join(part.read_text(encoding="ascii").strip() for part in parts)
    try:
        archive_bytes = base64.b64decode(encoded, validate=True)
        with zipfile.ZipFile(io.BytesIO(archive_bytes)) as archive:
            for filename in sorted(archive.namelist()):
                ext = Path(filename).suffix.lower()
                if ext not in {".jpg", ".jpeg", ".png", ".webp"}:
                    continue
                raw = archive.read(filename)
                mime = "image/webp" if ext == ".webp" else "image/png" if ext == ".png" else "image/jpeg"
                photos.append({
                    "name": Path(filename).stem,
                    "src": "data:{};base64,".format(mime) + base64.b64encode(raw).decode("ascii"),
                })
    except (OSError, ValueError, zipfile.BadZipFile) as exc:
        st.error("The bundled photo archive could not be opened: {}".format(exc))
        return []
    return photos


PHOTOS = load_photos()
if len(PHOTOS) != 10:
    st.warning("The cinematic experience expects 10 memory photos; {} were loaded.".format(len(PHOTOS)))

st.markdown(
    """<style>
    html,body,[data-testid="stAppViewContainer"],[data-testid="stMain"],
    [data-testid="stMainBlockContainer"],.stApp{margin:0!important;padding:0!important;
      width:100%!important;max-width:100%!important;height:100%!important;background:#07060c!important;overflow:hidden!important}
    [data-testid="stHeader"],[data-testid="stToolbar"],[data-testid="stSidebar"],
    [data-testid="stSidebarCollapsedControl"],#MainMenu,footer,header,.stDeployButton,
    [data-testid="stDecoration"]{display:none!important;visibility:hidden!important}
    .block-container{padding:0!important;max-width:100%!important}
    iframe[title="streamlit.components.v1.html"]{position:fixed!important;inset:0!important;
      width:100vw!important;height:100vh!important;border:0!important;z-index:999999!important}
    </style>""",
    unsafe_allow_html=True,
)

template_parts = sorted(ROOT.glob("site_template.gz.b64.*"))
if not template_parts:
    st.error("The cinematic HTML template is missing from the project bundle.")
    st.stop()
try:
    encoded_template = "".join(p.read_text(encoding="ascii").strip() for p in template_parts)
    template = gzip.decompress(base64.b64decode(encoded_template, validate=True)).decode("utf-8")
except (OSError, ValueError, gzip.BadGzipFile) as exc:
    st.error("The cinematic HTML template could not be loaded: {}".format(exc))
    st.stop()

payload = {
    "name": BIRTHDAY_NAME,
    "sender": SENDER_LINE,
    "opening": OPENING_LINE,
    "photos": PHOTOS,
}
html = template.replace("__DATA__", json.dumps(payload, ensure_ascii=False).replace("</", "<\\/"))
components.html(html, height=1000, scrolling=False)
