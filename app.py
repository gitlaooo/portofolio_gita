
import streamlit as st
from pathlib import Path

# ==========================================================
# 1. IMPORT ALL PORTFOLIO PAGES
# ==========================================================

import page1
import page2
import page3
import page4
import page5


# ==========================================================
# 2. PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="Gita Laura Insani | Economics & Business Research",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================================
# 3. THEME AND GLOBAL CSS
# ==========================================================

st.markdown("""
<style>

/* MAIN BACKGROUND */

.stApp {
    background-color: #F3EBDD;
    color: #493326;
}

/* GRID BACKGROUND */

[data-testid="stAppViewContainer"] {
    background-image:
        linear-gradient(
            rgba(118, 84, 59, 0.055) 1px,
            transparent 1px
        ),
        linear-gradient(
            90deg,
            rgba(118, 84, 59, 0.055) 1px,
            transparent 1px
        );
    background-size: 36px 36px;
}

/* MAIN CONTENT */

.block-container {
    max-width: 1450px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background-color: #E4D5BF;
    border-right: 1px solid #C8B397;
}

[data-testid="stSidebar"] h1 {
    font-family: 'Georgia', serif;
    color: #493326;
    font-size: 27px;
}

[data-testid="stSidebar"] p {
    color: #76543B;
}

/* RADIO NAVIGATION */

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    color: #493326;
    font-size: 14px;
    font-weight: 500;
}

/* BUTTONS */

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
    color: #FFFFFF;
    border-color: #493326;
}

/* REMOVE TOP DECORATIVE SPACE */

header[data-testid="stHeader"] {
    background: transparent;
}

/* RESPONSIVE IMAGE */

img {
    max-width: 100%;
}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# 4. SIDEBAR NAVIGATION
# ==========================================================

st.sidebar.markdown("""
<div style="
    font-family: Georgia, serif;
    font-size: 29px;
    font-weight: bold;
    color: #493326;
    margin-bottom: 5px;
">
    PORTFOLIO
</div>

<div style="
    font-size: 10px;
    letter-spacing: 2px;
    color: #76543B;
    margin-bottom: 25px;
">
    ECONOMICS & BUSINESS RESEARCH
</div>

<hr style="border: 0.5px solid #B89573;">
""", unsafe_allow_html=True)


pages = {
    "Home": "Home",
    "01  |  About Me": "About Me",
    "02  |  Education": "Education",
    "03  |  Experience & Activities": "Experience & Activities",
    "04  |  Data Analyst & Research Projects": "Data Analyst & Research Projects",
    "05  |  Contact": "Contact"
}


selected = st.sidebar.radio(
    "NAVIGATION",
    list(pages.keys()),
    index=0,
    label_visibility="visible"
)


st.sidebar.markdown("""
<hr style="border: 0.5px solid #B89573;">

<div style="
    font-size: 10px;
    letter-spacing: 1.5px;
    color: #76543B;
    line-height: 1.8;
">
    GITA LAURA INSANI<br>
    DEVELOPMENT ECONOMICS<br>
    2026 — 2027
</div>
""", unsafe_allow_html=True)


# ==========================================================
# 5. HOME — COVER PAGE
# ==========================================================

if selected == "Home":

    cover_path = Path(__file__).parent / "cover.png"

    if cover_path.exists():

        st.image(
            str(cover_path),
            use_container_width=True
        )

    else:

        st.error(
            "File cover.png tidak ditemukan. "
            "Pastikan cover.png berada sejajar dengan app.py."
        )


# ==========================================================
# 6. PAGE 1 — ABOUT ME
# ==========================================================

elif selected == "01  |  About Me":

    page1.show()


# ==========================================================
# 7. PAGE 2 — EDUCATION
# ==========================================================

elif selected == "02  |  Education":

    page2.show()


# ==========================================================
# 8. PAGE 3 — EXPERIENCE & ACTIVITIES
# ==========================================================

elif selected == "03  |  Experience & Activities":

    page3.show()


# ==========================================================
# 9. PAGE 4 — DATA ANALYST & RESEARCH PROJECTS
# ==========================================================

elif selected == "04  |  Data Analyst & Research Projects":

    page4.show()


# ==========================================================
# 10. PAGE 5 — CONTACT
# ==========================================================

elif selected == "05  |  Contact":

    page5.show()
