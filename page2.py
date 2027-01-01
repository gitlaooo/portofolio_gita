
import streamlit as st
from pathlib import Path

# ==================================================
# PAGE 2 — EDUCATION
# ==================================================

def show():

    BASE_DIR = Path(__file__).parent

    SMA_PHOTO = BASE_DIR / "sma5.jpeg"
    UNIVERSITY_PHOTO = BASE_DIR / "trisakti.jpeg"

    # ==================================================
    # EDITORIAL DESIGN
    # ==================================================

    st.html("""
    <style>

    .edu-topline {
        display: flex;
        justify-content: space-between;
        align-items: center;
        color: #76543B;
        font-size: 10px;
        font-weight: 700;
        letter-spacing: 2px;
        padding: 8px 0 18px;
    }

    .edu-heading {
        font-family: 'Playfair Display', serif;
        font-size: clamp(48px, 7vw, 76px);
        line-height: 1.05;
        letter-spacing: -3px;
        font-weight: 800;
        color: #493326;
        margin-bottom: 10px;
    }

    .edu-subtitle {
        color: #9B7655;
        font-size: 10px;
        font-weight: 700;
        letter-spacing: 3px;
        margin-bottom: 28px;
    }

    .edu-number {
        font-family: 'Playfair Display', serif;
        font-size: 42px;
        font-weight: 700;
        color: #493326;
        line-height: 1.2;
    }

    .edu-institution {
        font-family: 'Playfair Display', serif;
        font-size: clamp(23px, 3vw, 34px);
        line-height: 1.2;
        color: #493326;
        font-weight: 700;
        margin-bottom: 8px;
    }

    .edu-degree {
        color: #9B7655;
        font-size: 10px;
        font-weight: 700;
        letter-spacing: 1.7px;
        line-height: 1.8;
        margin-bottom: 16px;
    }

    .edu-period {
        color: #76543B;
        font-size: 10px;
        font-weight: 700;
        letter-spacing: 1.5px;
        padding: 8px 12px;
        background: rgba(228,213,191,.7);
        border: 1px solid rgba(118,84,59,.25);
        display: inline-block;
        margin-bottom: 17px;
    }

    .edu-description {
        color: #76543B;
        font-size: 13px;
        line-height: 1.85;
        text-align: justify;
    }

    .edu-photo-caption {
        color: #9B7655;
        font-size: 9px;
        letter-spacing: 2px;
        font-weight: 700;
        margin-top: 10px;
        text-align: right;
    }

    .edu-highlight {
        background: rgba(228,213,191,.55);
        border-left: 3px solid #9B7655;
        padding: 16px 19px;
        margin-top: 15px;
    }

    .edu-highlight-label {
        font-size: 9px;
        font-weight: 700;
        letter-spacing: 2px;
        color: #9B7655;
        margin-bottom: 7px;
    }

    .edu-highlight-text {
        font-family: 'Playfair Display', serif;
        font-size: 18px;
        line-height: 1.5;
        color: #493326;
        font-weight: 700;
    }

    .achievement-title {
        font-family: 'Playfair Display', serif;
        font-size: 25px;
        font-weight: 700;
        color: #493326;
        margin-bottom: 15px;
    }

    .achievement-item {
        display: flex;
        gap: 13px;
        padding: 12px 0;
        border-bottom: 1px solid rgba(118,84,59,.2);
    }

    .achievement-index {
        color: #B89573;
        font-family: 'Playfair Display', serif;
        font-size: 19px;
        font-weight: 700;
        min-width: 28px;
    }

    .achievement-content {
        color: #76543B;
        font-size: 12px;
        line-height: 1.75;
    }

    .achievement-content strong {
        color: #493326;
        font-weight: 700;
    }

    .edu-footer {
        display: flex;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 10px;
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
    <div class="edu-topline">
        <span>ECONOMICS & BUSINESS RESEARCH</span>
        <span>02 / EDUCATION</span>
    </div>

    <div class="edu-heading">
        EDUCATION
    </div>

    <div class="edu-subtitle">
        ACADEMIC JOURNEY · KNOWLEDGE · ACHIEVEMENTS
    </div>
    """)

    # ==================================================
    # UNIVERSITY
    # ==================================================

    st.write("")

    university_photo, university_info = st.columns(
        [1.05, 1.1],
        gap="large"
    )

    with university_photo:

        if UNIVERSITY_PHOTO.exists():

            st.image(
                str(UNIVERSITY_PHOTO),
                use_container_width=True
            )

            st.html("""
            <div class="edu-photo-caption">
                JAKARTA · INDONESIA
            </div>
            """)

        else:
            st.warning("File trisakti.jpeg belum ditemukan.")

    with university_info:

        st.html("""
        <div class="edu-period">
            SEPTEMBER 2024 — PRESENT
        </div>

        <div class="edu-institution">
            Universitas Trisakti
        </div>

        <div class="edu-degree">
            BACHELOR OF DEVELOPMENT ECONOMICS
            <br>
            FACULTY OF ECONOMICS AND BUSINESS
        </div>

        <div class="edu-description">
            Pursuing an undergraduate degree in Development
            Economics, with academic interests in economic
            research, quantitative methods, and the analysis
            of economic development.
        </div>

        <div class="edu-highlight">
            <div class="edu-highlight-label">
                CUMULATIVE GRADE POINT AVERAGE
            </div>
            <div class="edu-number">
                3.78 / 4.00
            </div>
            <div class="edu-description">
                114 of 144 credits completed.
            </div>
        </div>

        <div class="edu-highlight">
            <div class="edu-highlight-label">
                SCHOLARSHIP
            </div>
            <div class="edu-highlight-text">
                Full Community Nomination Scholarship
            </div>
            <div class="edu-description">
                Awarded by Partai Keadilan Sejahtera
                until graduation.
            </div>
        </div>
        """)

    # ==================================================
    # DIVIDER
    # ==================================================

    st.write("")
    st.divider()

    # ==================================================
    # HIGH SCHOOL
    # ==================================================

    school_info, school_photo = st.columns(
        [1.1, 1.05],
        gap="large"
    )

    with school_info:

        st.html("""
        <div class="edu-period">
            2021 — 2024
        </div>

        <div class="edu-institution">
            SMA Negeri 5
            <br>
            Tangerang Selatan
        </div>

        <div class="edu-degree">
            SENIOR HIGH SCHOOL
            <br>
            NATURAL SCIENCES MAJOR
        </div>

        <div class="edu-description">
            Completed senior high school in the Natural
            Sciences major, graduating as the second-best
            student with an average academic score of 90/100.
        </div>

        <div class="edu-highlight">
            <div class="edu-highlight-label">
                ACADEMIC ACHIEVEMENT
            </div>
            <div class="edu-number">
                90 / 100
            </div>
            <div class="edu-description">
                Average graduation score · Second-best graduate
            </div>
        </div>

        <div class="edu-highlight">
            <div class="edu-highlight-label">
                NATIONAL UNIVERSITY ENTRANCE TEST
            </div>
            <div class="edu-number">
                620
            </div>
            <div class="edu-description">
                Seleksi Nasional Berbasis Tes (SNBT) score
            </div>
        </div>
        """)

    with school_photo:

        if SMA_PHOTO.exists():

            st.image(
                str(SMA_PHOTO),
                use_container_width=True
            )

            st.html("""
            <div class="edu-photo-caption">
                TANGERANG SELATAN · INDONESIA
            </div>
            """)

        else:
            st.warning("File sma5.jpeg belum ditemukan.")

    # ==================================================
    # ACHIEVEMENTS & ACTIVITIES
    # ==================================================

    st.write("")
    st.write("")
    st.divider()

    st.html("""
    <div class="edu-subtitle">
        BEYOND THE CLASSROOM
    </div>

    <div class="achievement-title">
        Achievements & Activities
    </div>
    """)

    achievements = [
        (
            "01",
            "National Science Olympiad (OSN) in Physics 2024",
            "Participant"
        ),
        (
            "02",
            "2024 National State Budget (APBN) Competition",
            "Passed the selection stage"
        ),
        (
            "03",
            "Ratoh Jaroe Dance Competition — Ruang Karya Festival 2023",
            "2nd Place and Favorite Winner"
        )
    ]

    for number, title, result in achievements:

        st.html(f"""
        <div class="achievement-item">
            <div class="achievement-index">{number}</div>
            <div class="achievement-content">
                <strong>{title}</strong>
                <br>
                {result}
            </div>
        </div>
        """)

    # ==================================================
    # CLOSING
    # ==================================================

    st.write("")
    st.write("")

    st.html("""
    <div class="edu-highlight">
        <div class="edu-highlight-label">
            ACADEMIC JOURNEY
        </div>
        <div class="edu-highlight-text">
            Building Knowledge, Developing Perspectives,
            and Pursuing Excellence.
        </div>
    </div>

    <div class="edu-footer">
        <span>GITA LAURA INSANI</span>
        <span>02 — EDUCATION</span>
        <span>ECONOMICS & BUSINESS RESEARCH</span>
    </div>
    """)

