
import streamlit as st
import plotly.express as px
import pandas as pd

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Gita Laura Insani | Research Portfolio",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# COLOR PALETTE
# ==========================================

CREAM = "#F3EBDD"
SAND = "#E4D5BF"
CARAMEL = "#B89573"
MOCHA = "#76543B"
BROWN = "#493326"

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

/* MAIN BACKGROUND */

.stApp {
    background-color: #F3EBDD;
    background-image:
        linear-gradient(
            rgba(118,84,59,0.055) 1px,
            transparent 1px
        ),
        linear-gradient(
            90deg,
            rgba(118,84,59,0.055) 1px,
            transparent 1px
        );
    background-size: 36px 36px;
    color: #493326;
    font-family: 'DM Sans', sans-serif;
}

/* DECORATIVE DATA BACKGROUND */

[data-testid="stMain"] {
    background-image:
        radial-gradient(
            circle at 85% 10%,
            rgba(184,149,115,0.17),
            transparent 27%
        ),
        radial-gradient(
            circle at 8% 75%,
            rgba(118,84,59,0.08),
            transparent 25%
        );
}

/* TYPOGRAPHY */

h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    color: #493326 !important;
}

p, label, span {
    color: #493326;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background-color: #E8DCC9;
    border-right: 1px solid #D5C4AC;
}

[data-testid="stSidebar"] * {
    color: #493326;
}

/* HEADER */

[data-testid="stHeader"] {
    background: rgba(243,235,221,0.8);
}

/* RESEARCH CARD */

.research-card {
    background: rgba(228,213,191,0.92);
    border: 1px solid #CDB99E;
    border-radius: 16px;
    padding: 25px;
    box-shadow: 0 5px 20px rgba(73,51,38,0.06);
    margin-bottom: 15px;
}

/* HERO SECTION */

.hero-title {
    font-family: 'Playfair Display', serif;
    font-size: clamp(38px,5vw,62px);
    line-height: 1.15;
    color: #493326;
    margin: 15px 0;
}

.hero-text {
    font-size: 16px;
    line-height: 1.8;
    color: #76543B;
}

.eyebrow {
    color: #76543B;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
}

/* BUTTON */

div.stButton > button {
    background-color: #76543B;
    color: white;
    border: none;
    border-radius: 8px;
    padding: 10px 22px;
}

div.stButton > button:hover {
    background-color: #493326;
    color: white;
}

/* METRIC */

[data-testid="stMetric"] {
    background: rgba(228,213,191,0.85);
    border: 1px solid #D5C4AC;
    border-radius: 12px;
    padding: 16px;
}

/* DIVIDER */

hr {
    border-color: #D5C4AC;
}

/* DATA VISUALIZATION */

[data-testid="stPlotlyChart"] {
    background: rgba(228,213,191,0.65);
    border-radius: 12px;
    padding: 10px;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #76543B;
    font-size: 12px;
    padding: 25px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    st.markdown("# GLI.")
    st.caption("ECONOMICS & BUSINESS RESEARCH")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Home",
            "About Me",
            "Experience",
            "Research Projects",
            "Business Insights",
            "Contact"
        ]
    )

    st.divider()

    st.markdown("**GITA LAURA INSANI**")
    st.caption("Development Economics Student")
    st.caption("Universitas Trisakti")


# ==========================================
# HOME PAGE
# ==========================================

if page == "Home":

    st.markdown(
        '<p class="eyebrow">'
        'ECONOMICS · BUSINESS · RESEARCH'
        '</p>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns([1.7, 1])

    with col1:

        st.markdown(
            """
            <div class="hero-title">
            Understanding the Economy
            Through Data.
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown(
            """
            <div class="hero-text">
            Hello, I'm <b>Gita Laura Insani</b>,
            an undergraduate Development Economics
            student at Universitas Trisakti.

            <br><br>

            I am interested in economic research,
            business analysis, quantitative methods,
            and data analytics.
            </div>
            """,
            unsafe_allow_html=True
        )

        st.write("")

        st.button("Explore My Research ↓")

    with col2:

        st.markdown(
            """
            <div class="research-card">

            <p class="eyebrow">
            MY RESEARCH INTERESTS
            </p>

            <h3>01. Economic Research</h3>
            <h3>02. Business Analysis</h3>
            <h3>03. Quantitative Research</h3>
            <h3>04. Data Analytics</h3>

            </div>
            """,
            unsafe_allow_html=True
        )

    st.divider()

    st.markdown("## Academic Overview")

    c1, c2, c3 = st.columns(3)

    c1.metric("GPA", "3.78 / 4.00")
    c2.metric("Major", "Development Economics")
    c3.metric("University", "Trisakti")

    st.divider()

    st.markdown("## Featured Research")

    st.markdown(
        """
        <div class="research-card">

        <p class="eyebrow">
        TIME SERIES · ECONOMETRICS
        </p>

        <h2>Indonesia Economic Growth Analysis</h2>

        <p>
        An academic research project exploring
        economic growth using time-series data
        and the ARDL approach.
        </p>

        <b>Tools:</b> EViews · Excel

        </div>
        """,
        unsafe_allow_html=True
    )

    # Sample chart - replace with actual research data
    df = pd.DataFrame({
        "Year": [2020, 2021, 2022, 2023, 2024],
        "Growth": [-2.1, 3.7, 5.3, 5.0, 5.1]
    })

    fig = px.line(
        df,
        x="Year",
        y="Growth",
        markers=True,
        title="Illustrative Economic Growth Trend"
    )

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(228,213,191,0.65)",
        font_color="#493326",
        title_font_color="#493326",
        xaxis=dict(
            showgrid=True,
            gridcolor="#D5C4AC"
        ),
        yaxis=dict(
            showgrid=True,
            gridcolor="#D5C4AC"
        )
    )

    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "Illustrative data only. Replace with verified research data."
    )


# ==========================================
# ABOUT ME
# ==========================================

elif page == "About Me":

    st.title("About Me")

    st.write(
        """
        I am a Development Economics student
        interested in economic research,
        quantitative analysis, and business insights.
        """
    )

    st.markdown("## Education")

    st.markdown(
        """
        **Universitas Trisakti**

        Bachelor's Degree in Development Economics

        Faculty of Economics and Business

        GPA: 3.78 / 4.00
        """
    )

    st.markdown("## Areas of Interest")

    a, b = st.columns(2)

    a.markdown("**Economic Research**")
    a.markdown("**Quantitative Research**")

    b.markdown("**Business Analysis**")
    b.markdown("**Data Analytics**")


# ==========================================
# EXPERIENCE
# ==========================================

elif page == "Experience":

    st.title("Experience")

    st.info(
        "Academic and professional experiences "
        "will be added here."
    )


# ==========================================
# RESEARCH PROJECTS
# ==========================================

elif page == "Research Projects":

    st.title("Research Projects")

    st.info(
        "Research projects, methodologies, "
        "and findings will be presented here."
    )


# ==========================================
# BUSINESS INSIGHTS
# ==========================================

elif page == "Business Insights":

    st.title("Business Insights")

    st.info(
        "Industry analysis, international trade, "
        "and business insights will be presented here."
    )


# ==========================================
# CONTACT
# ==========================================

elif page == "Contact":

    st.title("Let's Connect")

    st.write(
        "Interested in economic research "
        "and collaboration?"
    )

    st.markdown(
        """
        **Email:** gitalaura5mei@gmail.com

        **GitHub:** https://github.com/gitlaooo

        **LinkedIn:** Add your LinkedIn profile URL.
        """
    )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div class="footer">
    GITA LAURA INSANI · ECONOMICS & BUSINESS RESEARCH
    <br>
    Research Portfolio · 2026
    </div>
    """,
    unsafe_allow_html=True
)
