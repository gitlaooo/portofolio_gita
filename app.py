
import streamlit as st
import importlib
from pathlib import Path

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================
st.set_page_config(
    page_title="Gita Laura Insani | Portfolio",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# 2. IMAGE FILES
# Sesuaikan nama dengan file asli di GitHub
# ==================================================
PHOTO = Path("foto.almet.png")
SOFTWARE = Path("logo.software.png")

# ==================================================
# 3. EDITORIAL MAGAZINE DESIGN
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
        radial-gradient(ellipse at 85% 25%, rgba(184,149,115,.15), transparent 45%);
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

section[data-testid="stSidebar"] h1 {
    font-family: 'Playfair Display', serif !important;
    color: var(--dark) !important;
}

section[data-testid="stSidebar"] p {
    color: var(--dark);
}

/* SIDEBAR RADIO */
section[data-testid="stSidebar"] div[role="radiogroup"] {
    gap: 9px;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label {
    padding: 9px 12px;
    border-radius: 6px;
    transition: background .2s ease;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background: rgba(118,84,59,.12);
}

/* MASTHEAD */
.masthead {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1px solid var(--mocha);
    padding: 10px 0 18px;
}

.brand {
    font-family: 'Playfair Display', serif;
    font-size: 29px;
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
    border: 1px solid rgba(118,84,59,.30);
    border-radius: 5px;
    padding: 34px;
}

/* ABSTRACT DATA BACKGROUND */
.cover:before {
    content: "";
    position: absolute;
    width: 600px;
    height: 600px;
    right: -260px;
    top: -260px;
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
    color: var(--mocha);
    position: relative;
    z-index: 1;
}

.portfolio-title {
    font-family: 'Playfair Display', serif;
    font-size: clamp(65px, 10vw, 125px);
    font-weight: 800;
    line-height: .95;
    letter-spacing: -5px;
    color: var(--dark);
    margin-top: 35px;
    position: relative;
    z-index: 1;
}

.cover-name {
    font-family: 'DM Sans', sans-serif;
    font-size: clamp(17px, 2vw, 24px);
    font-weight: 800;
    letter-spacing: 5px;
    color: var(--mocha);
    margin-top: 30px;
    position: relative;
    z-index: 1;
}

.cover-subtitle {
    font-family: 'Playfair Display', serif;
    font-size: 19px;
    font-style: italic;
    color: var(--mocha);
    margin-top: 12px;
    position: relative;
    z-index: 1;
}

.cover-role {
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2px;
    color: var(--mocha);
    margin-top: 22px;
    position: relative;
    z-index: 1;
}

.cover-description {
    font-size: 12px;
    letter-spacing: 1px;
    color: var(--mocha);
    margin-top: 14px;
    position: relative;
    z-index: 1;
}

/* PHOTO */
.photo-frame {
    border: 1px solid rgba(118,84,59,.3);
    padding: 7px;
    background: rgba(255,255,255,.25);
    border-radius: 5px;
}

.photo-caption {
    text-align: center;
    font-size: 9px;
    letter-spacing: 2px;
    color: var(--mocha);
    margin-top: 10px;
}

/* SOFTWARE */
.tool-title {
    font-family: 'Playfair Display', serif;
    font-size: clamp(25px, 3vw, 34px);
    font-weight: 700;
    color: var(--dark);
    margin-top: 35px;
    margin-bottom: 5px;
}

.tool-subtitle {
    font-size: 10px;
    letter-spacing: 3px;
    color: var(--mocha);
    margin-bottom: 15px;
}

/* FOOTER */
.footer {
    display: flex;
    justify-content: space-between;
    border-top: 1px solid rgba(118,84,59,.35);
    margin-top: 35px;
    padding-top: 16px;
    font-size: 9px;
    letter-spacing: 2px;
    color: var(--mocha);
}

@media (max-width: 700px) {
    .portfolio-title {
        font-size: 65px;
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
# 4. SIDEBAR NAVIGATION
# ==================================================
with st.sidebar:

    st.markdown(
        "<div class='brand'>GLI.</div>",
        unsafe_allow_html=True
    )

    st.caption("ECONOMICS & BUSINESS RESEARCH")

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
# 5. HOME / PORTFOLIO COVER
# ==================================================
if selected == "Home":

    st.markdown("""
    <div class="masthead">
        <div class="brand">GLI.</div>
        <div class="masthead-detail">
            PERSONAL RESEARCH PORTFOLIO<br>
            ECONOMICS · DATA · BUSINESS
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    left, right = st.columns([1.3, 0.8], gap="large")

    with left:

        st.markdown("""
        <div class="cover">

            <div class="edition">
                ECONOMICS & BUSINESS RESEARCH
                &nbsp; · &nbsp; VOL. 01
                &nbsp; · &nbsp; 2026—2027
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
                RESEARCH &nbsp; / &nbsp;
                QUANTITATIVE ANALYSIS &nbsp; / &nbsp;
                BUSINESS INSIGHTS
            </div>

        </div>
        """, unsafe_allow_html=True)

    with right:

        if PHOTO.exists():

            st.markdown('<div class="photo-frame">', unsafe_allow_html=True)

            st.image(
                str(PHOTO),
                use_container_width=True
            )

            st.markdown('</div>', unsafe_allow_html=True)

            st.markdown("""
            <div class="photo-caption">
                DEVELOPMENT ECONOMICS · UNIVERSITAS TRISAKTI
            </div>
            """, unsafe_allow_html=True)

        else:
            st.warning(
                "Foto belum ditemukan. Periksa nama file foto di repository."
            )

    # SOFTWARE SECTION
    st.markdown("""
    <div class="tool-title">
        SOFTWARE AND ANALYTICAL TOOLS
    </div>
    <div class="tool-subtitle">
        RESEARCH · ECONOMETRICS · DATA ANALYSIS
    </div>
    """, unsafe_allow_html=True)

    if SOFTWARE.exists():

        st.image(
            str(SOFTWARE),
            use_container_width=True
        )

    else:
        st.warning(
            "Logo software belum ditemukan. Periksa nama file di repository."
        )

    # FOOTER
    st.markdown("""
    <div class="footer">
        <span>GITA LAURA INSANI</span>
        <span>ECONOMICS · RESEARCH · DATA</span>
        <span>2026—2027</span>
    </div>
    """, unsafe_allow_html=True)

# ==================================================
# 6. PAGE NAVIGATION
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

        st.error(
            f"Terjadi kesalahan saat membuka {module_name}.py"
        )

        st.code(str(error))
