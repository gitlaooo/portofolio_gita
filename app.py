
import streamlit as st
import streamlit.components.v1 as components

# =====================================
# PAGE CONFIG
# =====================================
st.set_page_config(
    page_title="Gita Laura Insani | Portfolio",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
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

/* SIDEBAR */
section[data-testid="stSidebar"] {
    background: #E4D5BF;
    border-right: 1px solid rgba(118,84,59,0.2);
}

section[data-testid="stSidebar"] h1 {
    font-family: 'Playfair Display', serif !important;
    color: #493326 !important;
}

section[data-testid="stSidebar"] p {
    color: #76543B;
}

/* BRAND */
.brand {
    font-family: 'Playfair Display', serif;
    font-size: 29px;
    font-weight: 700;
    letter-spacing: 2px;
    color: #493326;
}

.top-label {
    font-size: 11px;
    letter-spacing: 3px;
    color: #76543B;
    text-align: right;
    padding-top: 10px;
}

/* BACKGROUND DECORATION */
.decoration {
    position: fixed;
    right: 0;
    bottom: 0;
    width: 50%;
    height: 60%;
    opacity: 0.10;
    pointer-events: none;
    z-index: 0;
}

/* FOOTER */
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
# BACKGROUND DATA ILLUSTRATION
# =====================================
components.html("""
<svg class="decoration" viewBox="0 0 700 450"
     xmlns="http://www.w3.org/2000/svg">
    <g fill="none" stroke="#76543B" stroke-width="2">
        <path d="M0 100 H700 M0 200 H700 M0 300 H700"/>
        <path d="M100 0 V450 M250 0 V450 M400 0 V450 M550 0 V450"/>
        <path d="M0 350 L120 290 L230 320 L350 180
                 L460 220 L570 90 L700 130"/>
        <path d="M0 400 L150 370 L270 310 L400 350
                 L520 260 L700 220"/>
    </g>
    <g fill="#B89573">
        <circle cx="120" cy="290" r="6"/>
        <circle cx="350" cy="180" r="6"/>
        <circle cx="570" cy="90" r="6"/>
    </g>
</svg>
""", height=0)

# =====================================
# SIDEBAR NAVIGATION
# =====================================
with st.sidebar:

    st.markdown(
        '<div class="brand">GLI.</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p style="font-size:10px;letter-spacing:2px;">'
        'ECONOMICS & BUSINESS RESEARCH</p>',
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.markdown("### PORTFOLIO MENU")

    selected = st.radio(
        "Navigate",
        [
            "01 · About Me",
            "02 · Education",
            "03 · Experience & Activities",
            "04 · Data Analyst & Research",
            "05 · Contact"
        ],
        label_visibility="collapsed"
    )

    st.markdown("---")

    st.caption("Gita Laura Insani")
    st.caption("Development Economics")

# =====================================
# HEADER
# =====================================
left, right = st.columns([1, 2])

with left:
    st.markdown(
        '<div class="brand">PORTFOLIO.</div>',
        unsafe_allow_html=True
    )

with right:
    st.markdown(
        '<div class="top-label">'
        'RESEARCH · DATA · BUSINESS INSIGHTS'
        '</div>',
        unsafe_allow_html=True
    )

st.markdown("---")

# =====================================
# PAGE ROUTING
# =====================================
if selected == "01 · About Me":
    import page1
    page1.show()

elif selected == "02 · Education":
    import page2
    page2.show()

elif selected == "03 · Experience & Activities":
    import page3
    page3.show()

elif selected == "04 · Data Analyst & Research":
    import page4
    page4.show()

elif selected == "05 · Contact":
    import page5
    page5.show()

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
