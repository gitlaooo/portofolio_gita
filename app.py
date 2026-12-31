
import streamlit as st
from pathlib import Path

# ==========================================
# PAGE CONFIGURATION
# ==========================================
st.set_page_config(
    page_title="Gita Laura Insani | Research Portfolio",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# GANTI NAMA FILE DI SINI JIKA BERBEDA
PHOTO = Path("foto.almet.jpeg")
SOFTWARE = Path("logo.software.png")

# ==========================================
# EDITORIAL MAGAZINE DESIGN
# ==========================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@400;500;600;700;800&display=swap');

:root {
    --cream: #F3EBDD;
    --sand: #E4D5BF;
    --caramel: #B89573;
    --mocha: #76543B;
    --dark: #493326;
}

.stApp {
    background-color: var(--cream);
    background-image:
        linear-gradient(rgba(118,84,59,.045) 1px, transparent 1px),
        linear-gradient(90deg, rgba(118,84,59,.045) 1px, transparent 1px),
        radial-gradient(ellipse at 85% 25%, rgba(184,149,115,.20), transparent 40%);
    background-size: 42px 42px, 42px 42px, cover;
    font-family: 'DM Sans', sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1320px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    color: var(--dark) !important;
}

p {
    color: var(--mocha);
    line-height: 1.7;
}

/* SIDEBAR */
section[data-testid="stSidebar"] {
    background: #E4D5BF;
    border-right: 1px solid rgba(73,51,38,.15);
}

section[data-testid="stSidebar"] p {
    color: var(--dark);
}

/* TOP HEADER */
.masthead {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1px solid var(--mocha);
    padding: 10px 0 17px;
}

.masthead-brand {
    font-family: 'Playfair Display', serif;
    font-size: 25px;
    font-weight: 800;
    color: var(--dark);
    letter-spacing: 2px;
}

.masthead-detail {
    font-size: 10px;
    letter-spacing: 2px;
    color: var(--mocha);
    text-align: right;
}

/* COVER */
.cover {
    position: relative;
    overflow: hidden;
    background: linear-gradient(120deg, #E8DCC9 0%, #F3EBDD 65%, #E4D5BF 100%);
    border: 1px solid rgba(118,84,59,.25);
    padding: 38px 35px 32px;
    min-height: 540px;
}

/* DECORATIVE DATA BACKGROUND */
.cover:before {
    content: "";
    position: absolute;
    width: 600px;
    height: 600px;
    right: -220px;
    top: -210px;
    border: 1px solid rgba(118,84,59,.19);
    border-radius: 50%;
    box-shadow:
        0 0 0 40px rgba(118,84,59,.035),
        0 0 0 80px rgba(118,84,59,.035),
        0 0 0 120px rgba(118,84,59,.025);
    pointer-events: none;
}

.cover:after {
    content: "";
    position: absolute;
    left: 0;
    bottom: 0;
    width: 100%;
    height: 150px;
    background: linear-gradient(transparent, rgba(184,149,115,.08));
    pointer-events: none;
}

.edition {
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 4px;
    color: var(--mocha);
    position: relative;
    z-index: 1;
}

.cover-title {
    font-family: 'Playfair Display', serif;
    font-size: clamp(30px, 4vw, 53px);
    line-height: 1.08;
    font-weight: 800;
    letter-spacing: -1.5px;
    color: var(--dark);
    position: relative;
    z-index: 1;
    margin-top: 28px;
}

.cover-subtitle {
    font-family: 'Playfair Display', serif;
    font-size: 18px;
    font-style: italic;
    color: var(--mocha);
    margin-top: 18px;
    position: relative;
    z-index: 1;
}

.cover-role {
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2.5px;
    color: var(--mocha);
    margin-top: 23px;
    position: relative;
    z-index: 1;
}

.cover-description {
    font-size: 13px;
    line-height: 1.9;
    color: var(--mocha);
    max-width: 490px;
    margin-top: 18px;
    position: relative;
    z-index: 1;
}

/* PHOTO */
.photo-caption {
    font-size: 10px;
    letter-spacing: 2px;
    text-align: center;
    color: var(--mocha);
    margin-top: 8px;
}

/* TOOL SECTION */
.tool-heading {
    font-family: 'Playfair Display', serif;
    font-size: 24px;
    font-weight: 700;
    color: var(--dark);
    margin-top: 28px;
}

.tool-caption {
    font-size: 10px;
    letter-spacing: 2px;
    color: var(--mocha);
}

/* BOTTOM LINE */
.bottom-line {
    display: flex;
    justify-content: space-between;
    border-top: 1px solid rgba(118,84,59,.35);
    margin-top: 25px;
    padding-top: 14px;
    font-size: 9px;
    letter-spacing: 2px;
    color: var(--mocha);
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# SIDEBAR
# ==========================================
with st.sidebar:
    st.markdown(
        "<h1 style='font-family:Playfair Display'>GLI.</h1>",
        unsafe_allow_html=True
    )

    st.caption("ECONOMICS & BUSINESS RESEARCH")
    st.divider()

    st.markdown("### PORTFOLIO")

    st.markdown("**HOME**")
    st.caption("Portfolio Cover")

    st.divider()

    st.markdown("### EXPLORE PAGES")
    st.caption("01 · About Me")
    st.caption("02 · Education")
    st.caption("03 · Experience & Activities")
    st.caption("04 · Data Analyst & Research")
    st.caption("05 · Contact")

    st.divider()
    st.caption("Gita Laura Insani · 2026–2027")

# ==========================================
# MASTHEAD
# ==========================================
st.markdown("""
<div class="masthead">
    <div class="masthead-brand">GLI.</div>
    <div class="masthead-detail">
        PERSONAL RESEARCH PORTFOLIO<br>
        ECONOMICS · DATA · BUSINESS
    </div>
</div>
""", unsafe_allow_html=True)

# ==========================================
# MAIN COVER
# ==========================================
st.markdown("""
<div class="cover">
    <div class="edition">
        ECONOMICS & BUSINESS RESEARCH · VOL. 01 · 2026/2027
    </div>
</div>
""", unsafe_allow_html=True)

# Overlay cover content using columns
left, right = st.columns([1.35, 0.85], gap="large")

with left:
    st.markdown("""
    <div class="cover-title">
        GITA LAURA<br>
        INSANI.
    </div>

    <div class="cover-subtitle">
        Understanding the Economy Through Data.
    </div>

    <div class="cover-role">
        DEVELOPMENT ECONOMICS STUDENT
    </div>

    <div class="cover-description">
        Research &nbsp; / &nbsp;
        Quantitative Analysis &nbsp; / &nbsp;
        Business Insights
        <br><br>
        Exploring economic perspectives through research,
        data analysis, and analytical thinking.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

with right:
    if PHOTO.exists():
        st.image(
            str(PHOTO),
            use_container_width=True
        )
        st.markdown(
            '<div class="photo-caption">'
            'DEVELOPMENT ECONOMICS · UNIVERSITAS TRISAKTI'
            '</div>',
            unsafe_allow_html=True
        )
    else:
        st.warning("Foto tidak ditemukan. Periksa nama file foto.")

# ==========================================
# SOFTWARE TOOL STRIP
# ==========================================
st.markdown("""
<div class="tool-heading">Research Toolkit.</div>
<div class="tool-caption">
    SOFTWARE & ANALYTICAL TOOLS
</div>
""", unsafe_allow_html=True)

if SOFTWARE.exists():
    st.image(
        str(SOFTWARE),
        use_container_width=True
    )
else:
    st.warning("Logo software tidak ditemukan. Periksa nama file logo.")

# ==========================================
# FOOTER
# ==========================================
st.markdown("""
<div class="bottom-line">
    <span>GITA LAURA INSANI</span>
    <span>ECONOMICS · RESEARCH · DATA</span>
    <span>2026—2027</span>
</div>
""", unsafe_allow_html=True)
