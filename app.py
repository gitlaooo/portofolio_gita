
import streamlit as st
from pathlib import Path

import page1
import page2
import page3
import page4
import page5


# ==========================================================
# 1. CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="Gita Laura Insani | Portfolio",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).parent


# ==========================================================
# 2. GLOBAL DESIGN
# ==========================================================

st.markdown("""
<style>

@import url(
'https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700;800&display=swap'
);

.stApp {
    background-color: #F3EBDD;
    color: #493326;
}

[data-testid="stAppViewContainer"] {
    background-image:
        linear-gradient(
            rgba(118,84,59,.055) 1px,
            transparent 1px
        ),
        linear-gradient(
            90deg,
            rgba(118,84,59,.055) 1px,
            transparent 1px
        );
    background-size: 36px 36px;
}

.block-container {
    max-width: 1450px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background-color: #E4D5BF;
    border-right: 1px solid #C8B397;
}

[data-testid="stSidebar"] p {
    color: #493326;
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    color: #493326;
    font-size: 13px;
    font-weight: 600;
}

.stButton button,
.stLinkButton a {
    background-color: #76543B;
    color: #F3EBDD;
    border: 1px solid #76543B;
    border-radius: 3px;
}

.stButton button:hover,
.stLinkButton a:hover {
    background-color: #493326;
    color: white;
    border-color: #493326;
}

[data-testid="stHeader"] {
    background: transparent;
}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# 3. SIDEBAR NAVIGATION
# ==========================================================

st.sidebar.markdown("""
<div style="
    font-family:'Playfair Display',serif;
    font-size:32px;
    font-weight:800;
    color:#493326;
    margin-bottom:5px;
">
    PORTFOLIO
</div>

<div style="
    font-family:'DM Sans',sans-serif;
    font-size:10px;
    letter-spacing:2px;
    color:#76543B;
    line-height:1.8;
    margin-bottom:24px;
">
    ECONOMICS & BUSINESS RESEARCH
</div>

<hr style="border:0;border-top:1px solid #B89573;">
""", unsafe_allow_html=True)


navigation = {
    "Home": "Home",
    "01  |  About Me": "About Me",
    "02  |  Education": "Education",
    "03  |  Experience & Activities": "Experience & Activities",
    "04  |  Data Analyst & Research Projects": "Data Analyst & Research Projects",
    "05  |  Contact": "Contact"
}

selected = st.sidebar.radio(
    "NAVIGATION",
    options=list(navigation.keys()),
    index=0
)


st.sidebar.markdown("""
<hr style="border:0;border-top:1px solid #B89573;">

<div style="
    font-size:10px;
    letter-spacing:1.5px;
    line-height:2;
    color:#76543B;
">
    GITA LAURA INSANI<br>
    DEVELOPMENT ECONOMICS<br>
    2026 — 2027
</div>
""", unsafe_allow_html=True)


# ==========================================================
# 4. HOME — PORTFOLIO COVER
# ==========================================================

if selected == "Home":

    # COVER IMAGE

    cover_path = BASE_DIR / "cover.png"

    if cover_path.is_file():

        st.image(
            str(cover_path),
            use_container_width=True
        )

    else:

        st.error(
            "Cover tidak ditemukan. "
            "Pastikan cover.png berada sejajar dengan app.py."
        )

    # SOFTWARE AND ANALYTICAL TOOLS

    st.markdown("""
    <div style="
        margin-top:35px;
        margin-bottom:8px;
        font-family:'Playfair Display',serif;
        font-size:clamp(26px,4vw,36px);
        font-weight:700;
        color:#493326;
    ">
        Software and Analytical Tools
    </div>

    <div style="
        font-family:'DM Sans',sans-serif;
        font-size:13px;
        line-height:1.8;
        color:#76543B;
        margin-bottom:20px;
    ">
        Statistical software, econometric applications,
        and programming tools supporting economic research
        and quantitative data analysis.
    </div>
    """, unsafe_allow_html=True)

    # SOFTWARE IMAGE

    software_path = BASE_DIR / "logo.software.png"

    if software_path.is_file():

        st.image(
            str(software_path),
            use_container_width=True
        )

    else:

        st.warning(
            "Gambar logo.software.png belum ditemukan. "
            "Pastikan nama dan lokasi file sudah benar."
        )

    # FOOTER

    st.markdown("""
    <div style="
        border-top:1px solid #B89573;
        margin-top:35px;
        padding-top:15px;
        display:flex;
        justify-content:space-between;
        flex-wrap:wrap;
        gap:10px;
        font-size:9px;
        letter-spacing:1.5px;
        color:#76543B;
    ">
        <span>GITA LAURA INSANI</span>
        <span>ECONOMICS · RESEARCH · DATA</span>
        <span>2026 — 2027</span>
    </div>
    """, unsafe_allow_html=True)


# ==========================================================
# 5. PAGE 1 — ABOUT ME
# ==========================================================

elif selected == "01  |  About Me":
    page1.show()


# ==========================================================
# 6. PAGE 2 — EDUCATION
# ==========================================================

elif selected == "02  |  Education":
    page2.show()


# ==========================================================
# 7. PAGE 3 — EXPERIENCE & ACTIVITIES
# ==========================================================

elif selected == "03  |  Experience & Activities":
    page3.show()


# ==========================================================
# 8. PAGE 4 — DATA ANALYST & RESEARCH PROJECTS
# ==========================================================

elif selected == "04  |  Data Analyst & Research Projects":
    page4.show()


# ==========================================================
# 9. PAGE 5 — CONTACT
# ==========================================================

elif selected == "05  |  Contact":
    page5.show()
