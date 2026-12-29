import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).parent
sys.path.append(str(ROOT))

from utils.detection_utils import DetectionManager

st.set_page_config(
    page_title="HeritageLens AI",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- Session state ----------
if "detection_manager" not in st.session_state:
    st.session_state.detection_manager = DetectionManager()
if "detection_results" not in st.session_state:
    st.session_state.detection_results = []
if "video_detection_active" not in st.session_state:
    st.session_state.video_detection_active = False

# ---------- Theme ----------
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;600&family=Inter:wght@300;400;500;600&display=swap');

:root { --gold: #c9a96a; --gold-soft: #f0dfb8; --ink: #0a0a0b; --text: #ece8df; --muted: #96918a; --line: rgba(201,169,106,.18); }

.stApp {
    background: radial-gradient(900px 500px at 75% -5%, rgba(201,169,106,.13), transparent 70%), var(--ink);
    color: var(--text); font-family: 'Inter', sans-serif;
}
header[data-testid="stHeader"] { background: transparent; }
.block-container { max-width: 1140px; padding-top: 3.5rem; }
section[data-testid="stSidebar"] { background: #0e0e10; border-right: 1px solid var(--line); }
section[data-testid="stSidebar"] * { color: var(--text); }
[data-testid="stSidebarNav"] a { border-radius: 8px; padding: .5rem .75rem; }
[data-testid="stSidebarNav"] li:first-child a { font-size: 0; }
[data-testid="stSidebarNav"] li:first-child a * { display: none; }
[data-testid="stSidebarNav"] li:first-child a::after { content: "Home"; font-size: .875rem; color: var(--text); }

.stApp h1, .stApp h2, .stApp h3 { font-family: 'Playfair Display', Georgia, serif; font-weight: 500; color: #f7f3ea; }

.hl-hero { text-align: center; padding: 4.5rem 1rem 3rem; animation: rise .8s ease both; }
.hl-eyebrow { color: var(--gold); letter-spacing: .32em; font-size: .7rem; font-weight: 500; text-transform: uppercase; }
.hl-hero h1 { font-size: clamp(3rem, 8vw, 6rem); line-height: 1.05; margin: 1.4rem 0; padding: 0; letter-spacing: -.02em; }
.hl-hero h1 .hl-accent {
    font-style: italic; background: linear-gradient(100deg, #a8864a, var(--gold-soft), #a8864a);
    background-size: 200% auto; -webkit-background-clip: text; background-clip: text;
    -webkit-text-fill-color: transparent; animation: shine 6s linear infinite;
}
.hl-hero p { max-width: 600px; margin: 0 auto; color: var(--muted); font-weight: 400; font-size: 1.1rem; line-height: 1.85; }

.hl-title { text-align: center; margin: 6rem 0 2.5rem; }
.hl-title h2 { margin: .8rem 0 0; padding: 0; font-size: 2.5rem; }

.hl-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 1rem; }
.hl-card {
    background: linear-gradient(180deg, rgba(255,255,255,.045), rgba(255,255,255,.01));
    border: 1px solid var(--line); border-radius: 16px; padding: 2rem 1.5rem;
    transition: transform .35s, border-color .35s, box-shadow .35s;
}
.hl-card:hover { transform: translateY(-6px); border-color: var(--gold); box-shadow: 0 24px 50px -24px rgba(201,169,106,.45); }
.hl-card svg { width: 30px; height: 30px; fill: none; stroke: var(--gold); stroke-width: 1.3; stroke-linecap: round; stroke-linejoin: round; }
.hl-card h3 { font-size: 1.25rem; margin: 1.6rem 0 .6rem; padding: 0; }
.hl-card p { color: var(--muted); font-weight: 400; font-size: .88rem; line-height: 1.7; margin: 0; }

.hl-step { border-top: 1px solid var(--line); padding-top: 1.4rem; }
.hl-step b { font: italic 500 1.6rem 'Playfair Display', Georgia, serif; color: var(--gold); }
.hl-step h3 { font-size: 1.2rem; margin: .7rem 0 .3rem; padding: 0; }
.hl-step p { color: var(--muted); font-weight: 400; font-size: .86rem; line-height: 1.7; }

[data-testid="stPageLink"] a { border: 1px solid var(--line); border-radius: 99px; justify-content: center; padding: .75rem; transition: .3s; }
[data-testid="stPageLink"] a:hover { border-color: var(--gold); background: rgba(201,169,106,.1); }
[data-testid="stPageLink"] p { color: var(--gold-soft); font-weight: 500; font-size: .85rem; }
[data-testid="stColumn"]:first-child [data-testid="stPageLink"] a { background: linear-gradient(135deg, var(--gold-soft), var(--gold)); }
[data-testid="stColumn"]:first-child [data-testid="stPageLink"] p { color: #17120a; }

.hl-footer { text-align: center; color: var(--muted); letter-spacing: .2em; text-transform: uppercase; border-top: 1px solid var(--line); margin-top: 6rem; padding-top: 2rem; font-size: .68rem; }

@keyframes shine { to { background-position: 200% center; } }
@keyframes rise { from { opacity: 0; transform: translateY(18px); } }
@media (prefers-reduced-motion: reduce) { .hl-hero, .hl-hero h1 .hl-accent { animation: none; } }
@media (max-width: 1000px) { .hl-grid { grid-template-columns: repeat(2, 1fr); } }
@media (max-width: 640px) { .hl-grid { grid-template-columns: 1fr; } .hl-hero { padding-top: 2rem; } }
</style>
"""

# Thin line icons
ICONS = {
    "image": '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="m4 18 6-5 4 3 3-3 4 4"/>',
    "video": '<rect x="2" y="6" width="14" height="12" rx="2"/><path d="m16 11 6-4v10l-6-4"/>',
    "chart": '<path d="M3 3v18h18M8 17v-5M13 17V7M18 17v-8"/>',
    "book": '<path d="M12 6C9 4 6 4 3 5v14c3-1 6-1 9 1 3-2 6-2 9-1V5c-3-1-6-1-9 1v14"/>',
    "stone": '<path d="M7 21 8 6l4-3 4 3 1 15M4 21h16M8 11h8"/>',
    "temple": '<path d="M3 9 12 3l9 6H3M6 9v9M10 9v9M14 9v9M18 9v9M3 21h18"/>',
    "leaf": '<path d="M5 19C5 9 11 4 20 4c0 10-6 15-15 15M5 19c3-5 6-8 10-10"/>',
    "mountain": '<path d="m2 20 7-13 4 7 3-4 6 10H2"/>',
}


def html(content):
    st.markdown(content, unsafe_allow_html=True)


def section(eyebrow, title):
    html(f'<div class="hl-title"><div class="hl-eyebrow">{eyebrow}</div><h2>{title}</h2></div>')


def cards(items):
    body = "".join(
        f'<div class="hl-card"><svg viewBox="0 0 24 24">{ICONS[icon]}</svg><h3>{title}</h3><p>{text}</p></div>'
        for icon, title, text in items
    )
    html(f'<div class="hl-grid">{body}</div>')


def find_page(keyword):
    """Return the file in pages/ whose name contains the keyword."""
    for path in sorted((ROOT / "pages").glob("*.py")):
        if keyword in path.name.lower():
            return f"pages/{path.name}"
    return None


html(CSS)

# ---------- Hero ----------
html(
    '<div class="hl-hero">'
    '<div class="hl-eyebrow">AI-powered archaeological site mapping</div>'
    '<h1>Heritage<span class="hl-accent">Lens</span> AI</h1>'
    '<p>Detect and analyse heritage sites, ancient stone structures and cultural '
    'landmarks in your images and videos, using a custom-trained YOLOv11 model.</p>'
    '</div>'
)

# ---------- Quick actions (shown only for pages that exist) ----------
actions = [
    ("image", "Analyse an image"),
    ("video", "Analyse a video"),
    ("summary", "Open dashboard"),
    ("learn", "Learn about heritage"),
]
available = [(find_page(key), label) for key, label in actions]
available = [item for item in available if item[0]]
if available:
    st.write("")
    for col, (page, label) in zip(st.columns(len(available)), available):
        with col:
            st.page_link(page, label=label, use_container_width=True)

# ---------- Features ----------
section("What you can do", "Four tools, one lens")
cards([
    ("image", "Image Detection", "Upload one or more images and see bounding boxes with confidence scores."),
    ("video", "Video Analysis", "Run detection on local videos or YouTube links and get a summary."),
    ("chart", "Dashboard", "Explore statistics and charts built from your detection results."),
    ("book", "Learn", "Read about each heritage class and why it matters culturally."),
])

# ---------- Classes ----------
section("What the model sees", "Detection classes")
cards([
    ("stone", "Stone Structures", "Stones, pillars and ancient architectural elements."),
    ("temple", "Heritage Sites", "Temples, palaces, forts, museums and monuments."),
    ("leaf", "Crops and Farmland", "Agricultural landscapes and farming areas."),
    ("mountain", "Non-archaeological", "Natural landscapes such as deserts, water and mountains."),
])

# ---------- Steps ----------
section("Getting started", "From photo to insight")
steps = [
    ("01", "Upload", "Choose an image, a video or a YouTube link."),
    ("02", "Detect", "The model finds and labels what is in the scene."),
    ("03", "Review", "Check the results and charts on the dashboard."),
    ("04", "Learn", "Discover the story behind each detected class."),
]
for col, (number, title, text) in zip(st.columns(4), steps):
    with col:
        html(f'<div class="hl-step"><b>{number}</b><h3>{title}</h3><p>{text}</p></div>')

html('<div class="hl-footer">HeritageLens AI · Preserving heritage through technology</div>')
