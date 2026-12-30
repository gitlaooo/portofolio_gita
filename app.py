
import streamlit as st
import base64

# ==========================================
# PAGE CONFIG
# ==========================================
st.set_page_config(
    page_title="Gita Laura Insani | Portfolio",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================
# COLORS & BACKGROUND
# ==========================================
cream = "#F3EBDD"
sand = "#E4D5BF"
caramel = "#B89573"
mocha = "#76543B"
dark = "#493326"

# Abstract data-analysis illustration for background
svg_background = """
<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="900"
viewBox="0 0 1400 900">
<g fill="none" stroke="#A98B6C" opacity="0.16">
    <path d="M0 150 H1400 M0 300 H1400 M0 450 H1400
    M0 600 H1400 M0 750 H1400"/>
    <path d="M150 0 V900 M350 0 V900 M550 0 V900
    M750 0 V900 M950 0 V900 M1150 0 V900"/>
    <path stroke-width="4"
    d="M0 600 L160 480 L300 530 L450 320
    L600 390 L760 220 L900 290 L1060 120 L1220 200 L1400 60"/>
    <path stroke-width="3"
    d="M0 720 L180 680 L330 590 L490 650
    L650 490 L820 530 L980 400 L1140 450 L1400 300"/>
    <path stroke-width="2"
    d="M0 250 L200 300 L400 210 L600 260
    L800 170 L1000 220 L1200 120 L1400 160"/>
</g>
<g fill="#B89573" opacity="0.23">
    <circle cx="160" cy="480" r="9"/>
    <circle cx="450" cy="320" r="9"/>
    <circle cx="760" cy="220" r="9"/>
    <circle cx="1060" cy="120" r="9"/>
    <circle cx="1220" cy="200" r="9"/>
</g>
</svg>
"""

encoded_bg = base64.b64encode(
    svg_background.encode()
).decode()

# ==========================================
# CUSTOM CSS
# ==========================================
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

:root {{
    --cream: {cream};
    --sand: {sand};
    --caramel: {caramel};
    --mocha: {mocha};
    --dark: {dark};
}}

.stApp {{
    background-color: var(--cream);
    font-family: 'DM Sans', sans-serif;
}}

.stApp::before {{
    content: "";
    position: fixed;
    inset: 0;
    background-image: url("data:image/svg+xml;base64,{encoded_bg}");
    background-size: cover;
    background-position: center;
    opacity: 0.30;
    pointer-events: none;
    z-index: 0;
}}

header[data-testid="stHeader"] {{
    background: transparent;
}}

.block-container {{
    position: relative;
    z-index: 1;
    max-width: 1250px;
    padding-top: 1.5rem;
    padding-bottom: 4rem;
}}

h1, h2, h3 {{
    font-family: 'Playfair Display', serif !important;
    color: var(--dark) !important;
}}

p, li, label {{
    color: var(--mocha);
}}

.nav-label {{
    font-size: 11px;
    letter-spacing: 3px;
    color: var(--mocha);
    font-weight: 700;
    text-transform: uppercase;
}}

.brand {{
    font-family: 'Playfair Display', serif;
    color: var(--dark);
    font-size: 25px;
    font-weight: 700;
}}

.hero {{
    background: linear-gradient(
        120deg,
        rgba(228,213,191,0.94),
        rgba(243,235,221,0.92)
    );
    border: 1px solid rgba(118,84,59,0.20);
    border-radius: 8px;
    padding: 65px 55px;
    min-height: 480px;
    position: relative;
    overflow: hidden;
    box-shadow: 0 12px 35px rgba(73,51,38,0.07);
}}

.hero::after {{
    content: "";
    position: absolute;
    width: 400px;
    height: 400px;
    border: 1px solid rgba(118,84,59,0.16);
    border-radius: 50%;
    right: -120px;
    top: -120px;
}}

.hero-kicker {{
    letter-spacing: 4px;
    font-size: 12px;
    font-weight: 700;
    color: var(--mocha);
    text-transform: uppercase;
}}

.hero-name {{
    font-family: 'Playfair Display', serif;
    color: var(--dark);
    font-size: clamp(38px, 6vw, 75px);
    line-height: 1.1;
    font-weight: 700;
    margin-top: 25px;
}}

.hero-role {{
    font-size: 15px;
    letter-spacing: 2px;
    font-weight: 600;
    color: var(--mocha);
    margin-top: 22px;
}}

.hero-description {{
    font-size: 15px;
    line-height: 1.8;
    max-width: 620px;
    margin-top: 25px;
    color: var(--mocha);
}}

.hero-photo {{
    min-height: 320px;
    height: 100%;
    border: 1px dashed rgba(73,51,38,0.35);
    border-radius: 8px;
    background: rgba(243,235,221,0.45);
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
    color: var(--mocha);
    font-size: 13px;
    letter-spacing: 1px;
}}

.section-kicker {{
    color: var(--caramel);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 3px;
    text-transform: uppercase;
}}

.section-title {{
    font-family: 'Playfair Display', serif;
    color: var(--dark);
    font-size: 38px;
    font-weight: 700;
    margin-top: 8px;
}}

.info-card {{
    background: rgba(243,235,221,0.90);
    border: 1px solid rgba(118,84,59,0.18);
    border-radius: 7px;
    padding: 25px;
    min-height: 150px;
}}

.info-number {{
    font-family: 'Playfair Display', serif;
    color: var(--caramel);
    font-size: 30px;
}}

.info-heading {{
    color: var(--dark);
    font-size: 17px;
    font-weight: 700;
    margin-top: 8px;
}}

.info-description {{
    color: var(--mocha);
    font-size: 13px;
    line-height: 1.7;
    margin-top: 8px;
}}

.footer {{
    border-top: 1px solid rgba(118,84,59,0.25);
    padding-top: 20px;
    margin-top: 70px;
    color: var(--mocha);
    font-size: 11px;
    letter-spacing: 2px;
}}

div[role="radiogroup"] {{
    gap: 8px;
}}

div[role="radiogroup"] label {{
    background: rgba(228,213,191,0.55);
    border: 1px solid rgba(118,84,59,0.20);
    padding: 9px 15px;
    border-radius: 5px;
}}

div[role="radiogroup"] label:has(input:checked) {{
    background: var(--dark);
    color: white;
}}

div[role="radiogroup"] label:has(input:checked) p {{
    color: white !important;
}}

.stRadio > label {{
    display: none;
}}

</style>
""", unsafe_allow_html=True)

# ==========================================
# HEADER
# ==========================================
left, right = st.columns([1, 2])

with left:
    st.markdown(
        '<div class="brand">GLI.</div>',
        unsafe_allow_html=True
    )

with right:
    st.markdown(
        '<div style="text-align:right;padding-top:8px" '
        'class="nav-label">Economics · Research · Data</div>',
        unsafe_allow_html=True
    )

st.markdown("---")

# ==========================================
# PAGE NAVIGATION
# ==========================================
pages = [
    "01  About Me",
    "02  Education",
    "03  Experience & Activities",
    "04  Data Analyst & Research",
    "05  Contact"
]

selected_page = st.radio(
    "Navigation",
    pages,
    horizontal=True,
    label_visibility="collapsed"
)

st.markdown("<br>", unsafe_allow_html=True)

# ==========================================
# PAGE 1 — ABOUT ME
# ==========================================
if selected_page == pages[0]:

    st.markdown("""
    <div class="hero">
        <div class="hero-kicker">
            Economics & Business Research Portfolio
        </div>
        <div class="hero-name">
            Gita Laura<br>Insani.
        </div>
        <div class="hero-role">
            DEVELOPMENT ECONOMICS STUDENT
        </div>
        <div class="hero-description">
            Research · Data Analysis · Business Insights
            <br><br>
            Exploring economic issues and business opportunities
            through research, quantitative methods, and data.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div class="section-kicker">01 / About Me</div>
    <div class="section-title">A little introduction.</div>
    """, unsafe_allow_html=True)

    st.write(
        "Welcome to my portfolio. I am a Development Economics "
        "student interested in economic research, quantitative "
        "analysis, and understanding business through data."
    )

    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="info-card">
            <div class="info-number">01</div>
            <div class="info-heading">Research</div>
            <div class="info-description">
                Exploring economic questions through
                structured research.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="info-card">
            <div class="info-number">02</div>
            <div class="info-heading">Data Analysis</div>
            <div class="info-description">
                Working with quantitative methods
                and statistical tools.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="info-card">
            <div class="info-number">03</div>
            <div class="info-heading">Business Insights</div>
            <div class="info-description">
                Connecting economic perspectives
                with business understanding.
            </div>
        </div>
        """, unsafe_allow_html=True)


# ==========================================
# PAGE 2 — EDUCATION
# ==========================================
elif selected_page == pages[1]:

    st.markdown("""
    <div class="section-kicker">02 / Academic Background</div>
    <div class="section-title">Education.</div>
    """, unsafe_allow_html=True)

    st.write(
        "My academic journey and educational background."
    )

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div class="info-card">
        <div class="info-number">2022 — Present</div>
        <div class="info-heading">
            Universitas Trisakti
        </div>
        <div class="info-description">
            Faculty of Economics and Business<br>
            Development Economics<br>
            GPA: 3.78 / 4.00
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div class="section-kicker">Academic Interests</div>
    <div class="section-title">Areas of Learning.</div>
    """, unsafe_allow_html=True)

    a, b = st.columns(2)

    with a:
        st.markdown("""
        <div class="info-card">
            <div class="info-heading">Economic Analysis</div>
            <div class="info-description">
                Macroeconomics, regional economics,
                and economic development.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="info-card">
            <div class="info-heading">Quantitative Methods</div>
            <div class="info-description">
                Econometrics, statistics, and
                quantitative research methods.
            </div>
        </div>
        """, unsafe_allow_html=True)


# ==========================================
# PAGE 3 — EXPERIENCE & ACTIVITIES
# ==========================================
elif selected_page == pages[2]:

    st.markdown("""
    <div class="section-kicker">03 / Professional Journey</div>
    <div class="section-title">Experience & Activities.</div>
    """, unsafe_allow_html=True)

       st.write(
        "A collection of academic, organizational, "
        "training, and professional experiences."
    )

    st.markdown("<br>", unsafe_allow_html=True)

    experience_items = [
        ("01", "Academic & Research Activities",
         "Research assignments, academic projects, and collaborative work."),
        ("02", "Teaching & Academic Support",
         "Statistics teaching assistant experience."),
        ("03", "Training & Development",
         "Training, workshops, and professional development."),
        ("04", "Organizations & Activities",
         "Organizational participation and other activities.")
    ]

    for number, title, description in experience_items:
        st.markdown(f"""
        <div class="info-card">
            <div class="info-number">{number}</div>
            <div class="info-heading">{title}</div>
            <div class="info-description">{description}</div>
        </div>
        <br>
        """, unsafe_allow_html=True)


# ==========================================
# PAGE 4 — DATA ANALYST & RESEARCH
# ==========================================
elif selected_page == pages[3]:

    st.markdown("""
    <div class="section-kicker">04 / Selected Works</div>
    <div class="section-title">
        Data Analyst & Research Projects.
    </div>
    """, unsafe_allow_html=True)

    st.write(
        "A space to showcase research projects, data analysis, "
        "methodologies, and business-related insights."
    )

    st.markdown("<br>", unsafe_allow_html=True)

    project_items = [
        ("01", "Economic Growth Analysis",
         "Time-series analysis and economic growth research."),
        ("02", "Regional Fiscal Independence",
         "Regional financial analysis using panel data."),
        ("03", "Infrastructure & Regional Development",
         "Exploring regional infrastructure indicators."),
        ("04", "International Trade Analysis",
         "Exploring export, import, and trade balance data."),
        ("05", "Efficiency & Quantitative Research",
         "Quantitative methods and efficiency measurement.")
    ]

    for number, title, description in project_items:
        st.markdown(f"""
        <div class="info-card">
            <div class="info-number">{number}</div>
            <div class="info-heading">{title}</div>
            <div class="info-description">{description}</div>
        </div>
        <br>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="section-kicker">Tools & Software</div>
    <div class="section-title">My Toolkit.</div>
    """, unsafe_allow_html=True)

    tools = ["EViews 10", "IBM SPSS", "Python",
             "Anaconda", "Frontier Analyst", "Excel"]

    st.markdown(
        "  ·  ".join(tools)
    )


# ==========================================
# PAGE 5 — CONTACT
# ==========================================
elif selected_page == pages[4]:

    st.markdown("""
    <div class="section-kicker">05 / Get in Touch</div>
    <div class="section-title">Let's connect.</div>
    """, unsafe_allow_html=True)

    st.write(
        "Thank you for taking the time to explore my portfolio. "
        "I am open to research opportunities, collaboration, "
        "and professional connections."
    )

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div class="info-card">
        <div class="info-heading">Email</div>
        <div class="info-description">
            gitalaura5mei@gmail.com
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div class="info-card">
        <div class="info-heading">GitHub</div>
        <div class="info-description">
            github.com/gitlaooo
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div class="info-card">
        <div class="info-heading">LinkedIn</div>
        <div class="info-description">
            LinkedIn profile
        </div>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# FOOTER
# ==========================================
st.markdown("""
<div class="footer">
    GITA LAURA INSANI &nbsp; · &nbsp;
    ECONOMICS & BUSINESS RESEARCH PORTFOLIO
    <br><br>
    © 2026 — 2027
</div>
""", unsafe_allow_html=True)
