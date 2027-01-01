
import streamlit as st
from pathlib import Path

# ==================================================
# PAGE 1 — ABOUT ME
# ==================================================

def show():

    PHOTO = Path(__file__).parent / "foto.about.me.png"

    # ==================================================
    # DESIGN
    # ==================================================

    st.html("""
    <style>

    .about-topline {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 8px 0 18px 0;
        margin-bottom: 25px;
        color: #76543B;
        font-size: 10px;
        font-weight: 700;
        letter-spacing: 2px;
        border: none !important;
    }

    .about-heading {
        font-family: 'Playfair Display', serif;
        font-size: clamp(48px, 7vw, 76px);
        font-weight: 800;
        line-height: 1.05;
        letter-spacing: -3px;
        color: #493326;
        margin-bottom: 12px;
    }

    .about-subheading {
        font-size: 10px;
        letter-spacing: 3px;
        font-weight: 700;
        color: #9B7655;
        margin-bottom: 28px;
    }

    .profile-name {
        font-family: 'Playfair Display', serif;
        font-size: clamp(29px, 4vw, 43px);
        font-weight: 700;
        line-height: 1.15;
        color: #493326;
        margin-bottom: 12px;
    }

    .profile-position {
        font-size: 10px;
        font-weight: 700;
        letter-spacing: 1.5px;
        line-height: 1.9;
        color: #9B7655;
        margin-bottom: 22px;
    }

    .profile-intro {
        color: #76543B;
        font-size: 13px;
        line-height: 1.95;
        text-align: justify;
    }

    .profile-caption {
        text-align: center;
        font-size: 9px;
        letter-spacing: 2px;
        color: #76543B;
        margin-top: 12px;
    }

    .section-heading {
        font-family: 'Playfair Display', serif;
        color: #493326;
        font-size: 27px;
        font-weight: 700;
        margin-bottom: 17px;
    }

    .section-kicker {
        color: #9B7655;
        font-size: 9px;
        font-weight: 700;
        letter-spacing: 2px;
        margin-bottom: 7px;
    }

    .academic-card {
        background: rgba(228,213,191,.55);
        border: 1px solid rgba(118,84,59,.22);
        border-radius: 5px;
        padding: 20px;
        min-height: 115px;
    }

    .academic-number {
        font-family: 'Playfair Display', serif;
        color: #493326;
        font-size: 30px;
        font-weight: 700;
    }

    .academic-label {
        color: #76543B;
        font-size: 10px;
        letter-spacing: 1.5px;
        margin-top: 7px;
    }

    .focus-card {
        background: rgba(228,213,191,.5);
        border-left: 3px solid #9B7655;
        padding: 18px;
        min-height: 145px;
        border-radius: 2px;
    }

    .focus-number {
        color: #B89573;
        font-size: 10px;
        letter-spacing: 2px;
        font-weight: 700;
    }

    .focus-title {
        font-family: 'Playfair Display', serif;
        font-size: 19px;
        font-weight: 700;
        color: #493326;
        margin-top: 9px;
    }

    .focus-desc {
        font-size: 11px;
        color: #76543B;
        line-height: 1.7;
        margin-top: 7px;
    }

    .closing-quote {
        background: rgba(228,213,191,.55);
        border: 1px solid rgba(118,84,59,.2);
        padding: 25px;
        color: #76543B;
        font-family: 'Playfair Display', serif;
        font-size: 20px;
        font-style: italic;
        line-height: 1.6;
        text-align: center;
    }

    .about-footer {
        display: flex;
        justify-content: space-between;
        gap: 10px;
        flex-wrap: wrap;
        border-top: 1px solid #B89573;
        padding-top: 15px;
        margin-top: 30px;
        color: #76543B;
        font-size: 9px;
        letter-spacing: 1.5px;
    }

    </style>
    """)

    # ==================================================
    # HEADER
    # ==================================================

    st.html("""
    <div class="about-topline">
        <span>ECONOMICS & BUSINESS RESEARCH</span>
        <span>01 / ABOUT ME</span>
    </div>

    <div class="about-heading">
        ABOUT ME
    </div>

    <div class="about-subheading">
        RESEARCHING ECONOMICS · UNDERSTANDING BUSINESS
    </div>
    """)

    # ==================================================
    # PROFILE
    # ==================================================

    photo_col, info_col = st.columns(
        [0.85, 1.3],
        gap="large"
    )

    with photo_col:

        if PHOTO.exists():

            st.image(
                str(PHOTO),
                use_container_width=True
            )

            st.html("""
            <div class="profile-caption">
                GITA LAURA INSANI
                <br>
                DEVELOPMENT ECONOMICS
            </div>
            """)

        else:

            st.warning(
                "Foto belum ditemukan. Periksa nama foto.about.me.png."
            )

    with info_col:

        st.html("""
        <div class="profile-name">
            Gita Laura Insani
        </div>

        <div class="profile-position">
            UNDERGRADUATE DEVELOPMENT ECONOMICS STUDENT
            <br>
            FACULTY OF ECONOMICS AND BUSINESS
            <br>
            UNIVERSITAS TRISAKTI
        </div>

        <div class="profile-intro">
            I am an undergraduate Development Economics student
            at Universitas Trisakti with a strong interest in
            economic research, quantitative analysis, and
            evidence-based decision-making.

            <br><br>

            My academic interests focus on understanding
            economic phenomena, examining development patterns,
            and exploring the relationships between economic
            variables through quantitative research methods.

            <br><br>

            I am particularly interested in applying econometric
            techniques and statistical analysis to transform
            economic data into meaningful findings. I aim to
            develop research that provides a deeper understanding
            of economic conditions and contributes to informed
            perspectives on economic and business issues.

            <br><br>

            Through academic projects and analytical activities,
            I continue to strengthen my research capabilities,
            critical thinking, and ability to communicate
            data-driven insights.
        </div>
        """)

    # ==================================================
    # ACADEMIC SNAPSHOT
    # ==================================================

    st.write("")
    st.write("")

    st.html("""
    <div class="section-kicker">
        ACADEMIC OVERVIEW
    </div>

    <div class="section-heading">
        Academic Snapshot
    </div>
    """)

    a, b, c = st.columns(3, gap="medium")

    with a:
        st.html("""
        <div class="academic-card">
            <div class="academic-number">3.78</div>
            <div class="academic-label">GPA / 4.00</div>
        </div>
        """)

    with b:
        st.html("""
        <div class="academic-card">
            <div class="academic-number">S1</div>
            <div class="academic-label">UNDERGRADUATE</div>
        </div>
        """)

    with c:
        st.html("""
        <div class="academic-card">
            <div class="academic-number">FEB</div>
            <div class="academic-label">UNIVERSITAS TRISAKTI</div>
        </div>
        """)

    # ==================================================
    # RESEARCH INTERESTS
    # ==================================================

    st.write("")
    st.write("")

    st.html("""
    <div class="section-kicker">
        AREAS OF SPECIAL INTEREST
    </div>

    <div class="section-heading">
        Research Interests
    </div>
    """)

    f1, f2, f3 = st.columns(3, gap="medium")

    with f1:
        st.html("""
        <div class="focus-card">
            <div class="focus-number">01 / ECONOMICS</div>
            <div class="focus-title">Economic Development</div>
            <div class="focus-desc">
                Exploring economic growth, regional development,
                fiscal conditions, and economic policy.
            </div>
        </div>
        """)

    with f2:
        st.html("""
        <div class="focus-card">
            <div class="focus-number">02 / QUANTITATIVE</div>
            <div class="focus-title">Econometric Research</div>
            <div class="focus-desc">
                Applying statistical and econometric methods
                to investigate economic relationships.
            </div>
        </div>
        """)

    with f3:
        st.html("""
        <div class="focus-card">
            <div class="focus-number">03 / BUSINESS</div>
            <div class="focus-title">Business Insights</div>
            <div class="focus-desc">
                Connecting economic research, data analysis,
                and business perspectives.
            </div>
        </div>
        """)

    # ==================================================
    # CLOSING STATEMENT
    # ==================================================

    st.write("")
    st.write("")

    st.html("""
    <div class="closing-quote">
        "Research is not only about understanding
        what the data shows, but also discovering
        what the findings mean for the economy."
    </div>

    <div class="about-footer">
        <span>GITA LAURA INSANI</span>
        <span>01 — ABOUT ME</span>
        <span>ECONOMICS & BUSINESS RESEARCH</span>
    </div>
    """)
