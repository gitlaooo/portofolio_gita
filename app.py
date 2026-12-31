\
import streamlit as st
import importlib
import textwrap
from pathlib import Path

# ==================================================
# 1. CONFIGURATION
# ==================================================
st.set_page_config(
    page_title="Economics & Business Research Portfolio",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Nama file mengikuti repository kamu
PHOTO = Path("foto.almet.png")
SOFTWARE = Path("logo.software.png")

# ==================================================
# 2. DESIGN SYSTEM
# ==================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Playfair+Display:wght@400;500;600;700;800&display=swap');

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
        linear-gradient(rgba(118,84,59,.055) 1px, transparent 1px),
        linear-gradient(90deg, rgba(118,84,59,.055) 1px, transparent 1px),
        radial-gradient(ellipse at 85% 20%, rgba(184,149,115,.16), transparent 45%);
    background-size: 42px 42px, 42px 42px, cover;
    font-family: 'DM Sans', sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1350px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    color: var(--dark) !important;
}

p {
    color: var(--mocha);
    line-height: 1.8;
}

/* SIDEBAR */
section[data-testid="stSidebar"] {
    background: var(--sand);
    border-right: 1px solid rgba(73,51,38,.16);
}

section[data-testid="stSidebar"] p {
    color: var(--dark);
}

section[data-testid="stSidebar"] div[role="radiogroup"] {
    gap: 8px;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label {
    padding: 9px 12px;
    border-radius: 6px;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background: rgba(118,84,59,.12);
}

/* DATA LOGO */
.data-brand {
    display: flex;
    align-items: center;
    gap: 12px;
    color: var(--dark);
}

.data-brand-icon {
    width: 43px;
    height: 43px;
    border: 1.5px solid var(--mocha);
    border-radius: 8px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: rgba(255,255,255,.18);
}

.data-brand-title {
    font-family: 'DM Sans', sans-serif;
    font-size: 14px;
    font-weight: 800;
    letter-spacing: 1.5px;
    color: var(--dark);
}

.data-brand-subtitle {
    font-size: 9px;
    letter-spacing: 1.5px;
    color: var(--mocha);
    margin-top: 3px;
}

/* MASTHEAD */
.masthead {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1px solid var(--mocha);
    padding: 12px 0 18px;
}

.masthead-title {
    font-family: 'DM Sans', sans-serif;
    font-size: 13px;
    font-weight: 800;
    letter-spacing: 2px;
    color: var(--dark);
}

.masthead-detail {
    font-size: 10px;
    line-height: 1.9;
    letter-spacing: 2px;
    text-align: right;
    color: var(--mocha);
}

/* COVER */
.cover {
    position: relative;
    overflow: hidden;
    background: linear-gradient(125deg, #E8DCC9, #F3EBDD 65%, #E4D5BF);
    border: 1px solid rgba(118,84,59,.3);
    border-radius: 5px;
    padding: 34px;
    min-height: 490px;
}

.cover:before {
    content: "";
    position: absolute;
    width: 530px;
    height: 530px;
    right: -250px;
    top: -240px;
    border: 1px solid rgba(118,84,59,.18);
    border-radius: 50%;
    box-shadow:
        0 0 0 40px rgba(118,84,59,.035),
        0 0 0 80px rgba(118,84,59,.035),
        0 0 0 120px rgba(118,84,59,.025);
    pointer-events: none;
}

.edition {
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 3px;
    line-height: 1.8;
    color: var(--mocha);
    position: relative;
    z-index: 1;
}

.portfolio-title {
    font-family: 'Playfair Display', serif;
    font-size: clamp(58px, 7.5vw, 105px);
    font-weight: 800;
    line-height: .98;
    letter-spacing: -4px;
    color: var(--dark);
    margin-top: 48px;
    position: relative;
    z-index: 1;
}

.cover-name {
    font-family: 'DM Sans', sans-serif;
    font-size: clamp(16px, 2vw, 22px);
    font-weight: 800;
    letter-spacing: 4px;
    color: var(--mocha);
    margin-top: 30px;
    position: relative;
    z-index: 1;
}

.cover-subtitle {
    font-family: 'Playfair Display', serif;
    font-size: 18px;
    font-style: italic;
    color: var(--mocha);
    margin-top: 13px;
    position: relative;
    z-index: 1;
}

.cover-role {
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2px;
    color: var(--mocha);
    margin-top: 25px;
    position: relative;
    z-index: 1;
}

.cover-description {
    font-size: 11px;
    line-height: 1.9;
    letter-spacing: 1px;
    color: var(--mocha);
    margin-top: 16px;
    position: relative;
    z-index: 1;
}

/* PHOTO */
.photo-frame {
    border: 1px solid rgba(118,84,59,.35);
    padding: 7px;
    background: rgba(255,255,255,.24);
    border-radius: 5px;
}

.photo-caption {
    text-align: center;
    font-size: 9px;
    letter-spacing: 1.5px;
    color: var(--mocha);
    margin-top: 10px;
}

/* SOFTWARE */
.tool-title {
    font-family: 'Playfair Display', serif;
    font-size: clamp(24px, 3vw, 34px);
    font-weight: 700;
    color: var(--dark);
    margin-top: 38px;
    margin-bottom: 5px;
}

.tool-subtitle {
    font-size: 10px;
    letter-spacing: 2.5px;
    color: var(--mocha);
    margin-bottom: 15px;
}

/* FOOTER */
.footer {
    display: flex;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 10px;
    border-top: 1px solid rgba(118,84,59,.35);
    margin-top: 35px;
    padding-top: 16px;
    font-size: 9px;
    letter-spacing: 2px;
    color: var(--mocha);
}

@media (max-width: 700px) {
    .portfolio-title {
        font-size: 58px;
        letter-spacing: -3px;
    }

    .cover {
        padding: 23px;
    }

    .cover-name {
        letter-spacing: 2px;
    }
}
</style>
""", unsafe_allow_html=True)

# ==================================================
# 3. DATA ANALYSIS LOGO
# ==================================================
DATA_LOGO = """
<div class="data-brand">
    <div class="data-brand-icon">
        <svg width="30" height="30" viewBox="0 0 32 32"
             fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M4 26V5 M4 26H29"
                  stroke="#76543B" stroke-width="1.5"/>
            <path d="M7 21L13 15L18 18L27 7"
                  stroke="#493326" stroke-width="2"
                  stroke-linecap="round" stroke-linejoin="round"/>
            <circle cx="13" cy="15" r="2" fill="#B89573"/>
            <circle cx="18" cy="18" r="2" fill="#B89573"/>
            <circle cx="27" cy="7" r="2" fill="#493326"/>
        </svg>
    </div>
    <div>
        <div class="data-brand-title">DATA & ANALYSIS</div>
        <div class="data-brand-subtitle">ECONOMICS RESEARCH</div>
    </div>
</div>
"""

# ==================================================
# 4. SIDEBAR NAVIGATION
# ==================================================
with st.sidebar:

    st.markdown(DATA_LOGO, unsafe_allow_html=True)

    st.divider()

    st.markdown("### PORTFOLIO MENU")

    selected = st.radio(
        "Navigate",
        [
            "Home",
            "01 · About Me",
            "02 · Education",
            "03 · Experience & Activities",
            "04 · Data Analyst & Research Projects",
            "05 · Contact"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.caption("Gita Laura Insani")
    st.caption("Development Economics")
    st.caption("2026 — 2027")


# ==================================================
# 5. HOME / COVER PAGE
# ==================================================

if selected == "Home":

    # ----------------------------------------------
    # MASTHEAD
    # ----------------------------------------------
    masthead_html = """
    <div class="masthead">
        <div class="data-brand">
            <div class="data-brand-icon">
                <svg width="30" height="30" viewBox="0 0 32 32"
                     fill="none" xmlns="http://www.w3.org/2000/svg">
                    <path d="M4 26V5 M4 26H29"
                          stroke="#76543B" stroke-width="1.5"/>
                    <path d="M7 21L13 15L18 18L27 7"
                          stroke="#493326" stroke-width="2"
                          stroke-linecap="round"
                          stroke-linejoin="round"/>
                    <circle cx="13" cy="15" r="2" fill="#B89573"/>
                    <circle cx="18" cy="18" r="2" fill="#B89573"/>
                    <circle cx="27" cy="7" r="2" fill="#493326"/>
                </svg>
            </div>
            <div>
                <div class="data-brand-title">DATA & ANALYSIS</div>
                <div class="data-brand-subtitle">ECONOMICS RESEARCH</div>
            </div>
        </div>

        <div class="masthead-detail">
            PERSONAL RESEARCH PORTFOLIO<br>
            ECONOMICS · DATA · BUSINESS
        </div>
    </div>
    """

    st.markdown(
        textwrap.dedent(masthead_html),
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # ----------------------------------------------
    # MAIN COVER
    # ----------------------------------------------
    left, right = st.columns(
        [1.3, 0.8],
        gap="large"
    )

    with left:

        cover_html = """
        <div class="cover">

            <div class="edition">
                ECONOMICS & BUSINESS RESEARCH
                · VOL. 01 · 2026—2027
            </div>

            <div class="portfolio-title">
                PORTFOLIO
            </div>

            <div class="cover-name">
                GITA LAURA INSANI
            </div>

            <div class="cover-subtitle">
                Understanding the Economy Through Data
            </div>

            <div class="cover-role">
                DEVELOPMENT ECONOMICS STUDENT
            </div>

            <div class="cover-description">
                RESEARCH / QUANTITATIVE ANALYSIS / BUSINESS INSIGHTS
            </div>

        </div>
        """

        st.markdown(
            textwrap.dedent(cover_html),
            unsafe_allow_html=True
        )

    # ----------------------------------------------
    # PROFILE PHOTO
    # ----------------------------------------------
    with right:

        if PHOTO.exists():

            st.markdown(
                '<div class="photo-frame">',
                unsafe_allow_html=True
            )

            st.image(
                str(PHOTO),
                use_container_width=True
            )

            st.markdown(
                '</div>',
                unsafe_allow_html=True
            )

            photo_caption = """
            <div class="photo-caption">
                DEVELOPMENT ECONOMICS · UNIVERSITAS TRISAKTI
            </div>
            """

            st.markdown(
                textwrap.dedent(photo_caption),
                unsafe_allow_html=True
            )

        else:
            st.warning(
                "Foto belum ditemukan. Periksa nama file foto.almet."
            )

    # ----------------------------------------------
    # SOFTWARE AND ANALYTICAL TOOLS
    # ----------------------------------------------
    st.markdown("<br>", unsafe_allow_html=True)

    tool_heading = """
    <div class="tool-title">
        SOFTWARE AND ANALYTICAL TOOLS
    </div>

    <div class="tool-subtitle">
        RESEARCH · ECONOMETRICS · DATA ANALYSIS
    </div>
    """

    st.markdown(
        textwrap.dedent(tool_heading),
        unsafe_allow_html=True
    )

    if SOFTWARE.exists():

        st.image(
            str(SOFTWARE),
            use_container_width=True
        )

    else:
        st.warning(
            "Logo software belum ditemukan. Periksa nama file logo.software."
        )

    # ----------------------------------------------
    # FOOTER
    # ----------------------------------------------
    footer_html = """
    <div class="footer">
        <span>GITA LAURA INSANI</span>
        <span>ECONOMICS · RESEARCH · DATA</span>
        <span>2026—2027</span>
    </div>
    """

    st.markdown(
        textwrap.dedent(footer_html),
        unsafe_allow_html=True
    )

# ==================================================
# 6. PAGE ROUTING
# ==================================================
else:

    pages = {
        "01 · About Me": "page1",
        "02 · Education": "page2",
        "03 · Experience & Activities": "page3",
        "04 · Data Analyst & Research Projects": "page4",
        "05 · Contact": "page5"
    }

    module_name = pages[selected]

    try:
        module = importlib.import_module(module_name)
        module = importlib.reload(module)

        if hasattr(module, "show"):
            module.show()
        else:
            st.error(
                f"File {module_name}.py belum memiliki fungsi show()."
            )

    except Exception as error:
        st.error(f"Halaman {module_name}.py belum siap.")
        st.code(str(error))
