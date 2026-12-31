
import streamlit as st
from pathlib import Path

# =====================================
# PAGE CONFIGURATION
# =====================================
st.set_page_config(
    page_title="Gita Laura Insani | Portfolio",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =====================================
# COLOR PALETTE
# =====================================
CREAM = "#F3EBDD"
SAND = "#E4D5BF"
CARAMEL = "#B89573"
MOCHA = "#76543B"
DARK = "#493326"

# =====================================
# CUSTOM CSS
# =====================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

.stApp {
    background-color: #F3EBDD;
    background-image:
        linear-gradient(rgba(184,149,115,0.07) 1px, transparent 1px),
        linear-gradient(90deg, rgba(184,149,115,0.07) 1px, transparent 1px),
        radial-gradient(circle at 85% 15%, rgba(184,149,115,0.17), transparent 35%);
    background-size: 40px 40px, 40px 40px, cover;
    font-family: 'DM Sans', sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    color: #493326 !important;
}

p {
    color: #76543B;
    line-height: 1.8;
}

.brand {
    font-family: 'Playfair Display', serif;
    font-size: 28px;
    font-weight: 700;
    letter-spacing: 2px;
    color: #493326;
}

.top-label {
    text-align: right;
    font-size: 11px;
    letter-spacing: 3px;
    color: #76543B;
    padding-top: 10px;
}

.section-number {
    font-size: 11px;
    letter-spacing: 4px;
    font-weight: 700;
    color: #B89573;
}

.section-heading {
    font-family: 'Playfair Display', serif;
    font-size: 42px;
    font-weight: 700;
    color: #493326;
    margin: 10px 0 20px;
}

.profile-panel {
    background: linear-gradient(125deg, #E4D5BF, #F3EBDD);
    border: 1px solid rgba(118,84,59,0.25);
    border-radius: 9px;
    padding: 38px;
    min-height: 400px;
    position: relative;
    overflow: hidden;
}

.profile-panel:after {
    content: "";
    position: absolute;
    width: 350px;
    height: 350px;
    right: -130px;
    top: -100px;
    border: 1px solid rgba(118,84,59,0.20);
    border-radius: 50%;
    box-shadow: 0 0 0 35px rgba(184,149,115,0.07),
                0 0 0 70px rgba(184,149,115,0.05);
}

.profile-kicker {
    font-size: 11px;
    letter-spacing: 3px;
    font-weight: 700;
    color: #76543B;
}

.profile-name {
    font-family: 'Playfair Display', serif;
    font-size: clamp(35px, 5vw, 64px);
    font-weight: 700;
    line-height: 1.15;
    color: #493326;
    margin-top: 35px;
}

.profile-role {
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 2px;
    color: #76543B;
    margin-top: 20px;
}

.profile-description {
    font-size: 14px;
    line-height: 1.9;
    color: #76543B;
    margin-top: 22px;
}

.content-card {
    background: rgba(255,255,255,0.45);
    border: 1px solid rgba(118,84,59,0.20);
    border-radius: 8px;
    padding: 25px;
    min-height: 140px;
}

.footer {
    border-top: 1px solid rgba(118,84,59,0.25);
    margin-top: 65px;
    padding-top: 20px;
    font-size: 10px;
    letter-spacing: 2px;
    color: #76543B;
}
</style>
""", unsafe_allow_html=True)

# =====================================
# HEADER
# =====================================
left, right = st.columns([1, 2])

with left:
    st.markdown(
        '<div class="brand">GLI.</div>',
        unsafe_allow_html=True
    )

with right:
    st.markdown(
        '<div class="top-label">ECONOMICS · RESEARCH · DATA</div>',
        unsafe_allow_html=True
    )

st.markdown("---")

# =====================================
# PAGE 1 — ABOUT ME
# =====================================
st.markdown("""
<div class="section-number">01 / PERSONAL PROFILE</div>
<div class="section-heading">About Me.</div>
""", unsafe_allow_html=True)

left, right = st.columns([1.5, 1], gap="large")

with left:
    st.markdown("""
    <div class="profile-panel">
        <div class="profile-kicker">
            ECONOMICS & BUSINESS RESEARCH
        </div>

        <div class="profile-name">
            Gita Laura<br>Insani.
        </div>

        <div class="profile-role">
            DEVELOPMENT ECONOMICS STUDENT
        </div>

        <div class="profile-description">
            RESEARCH | DATA ANALYSIS | BUSINESS INSIGHTS
            <br><br>
            An undergraduate Development Economics student
            interested in economic research, quantitative
            analysis, and understanding business through data.
        </div>
    </div>
    """, unsafe_allow_html=True)

with right:
    photo_path = Path("foto.almet")

    if photo_path.exists():
        st.image(str(photo_path), use_container_width=True)
    else:
        st.warning("Foto belum ditemukan. Periksa nama file foto.almet.")

st.markdown("<br>", unsafe_allow_html=True)

st.markdown("""
<div class="section-number">TOOLS & SOFTWARE</div>
<div class="section-heading">My Toolkit.</div>
""", unsafe_allow_html=True)

logo_path = Path("logo.software")

if logo_path.exists():
    st.image(str(logo_path), use_container_width=True)
else:
    st.warning("Logo software belum ditemukan. Periksa nama file logo.software.")

# =====================================
# FOOTER
# =====================================
st.markdown("""
<div class="footer">
    GITA LAURA INSANI · ECONOMICS & BUSINESS RESEARCH
    <br><br>
    © 2026 — 2027
</div>
""", unsafe_allow_html=True)
