
import streamlit as st

# ==================================================
# PAGE 5 — CONTACT
# ==================================================

def show():

    st.html("""
    <style>

    .contact-topline {
        display: flex;
        justify-content: space-between;
        color: #76543B;
        font-size: 10px;
        font-weight: 700;
        letter-spacing: 2px;
        padding: 8px 0 18px;
    }

    .contact-heading {
        font-family: 'Playfair Display', serif;
        font-size: clamp(48px, 7vw, 78px);
        line-height: 1.05;
        letter-spacing: -3px;
        color: #493326;
        font-weight: 800;
        margin-bottom: 12px;
    }

    .contact-subtitle {
        color: #9B7655;
        font-size: 10px;
        font-weight: 700;
        letter-spacing: 3px;
        margin-bottom: 35px;
    }

    .contact-cover {
        background: linear-gradient(
            135deg,
            rgba(228,213,191,.8),
            rgba(243,235,221,.95)
        );
        border: 1px solid rgba(118,84,59,.25);
        padding: 38px 32px;
        position: relative;
        overflow: hidden;
    }

    .contact-symbol {
        width: 76px;
        height: 76px;
        border: 1px solid #9B7655;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        margin-bottom: 28px;
        background: rgba(243,235,221,.7);
    }

    .contact-name {
        font-family: 'Playfair Display', serif;
        font-size: clamp(27px, 4vw, 43px);
        line-height: 1.2;
        color: #493326;
        font-weight: 700;
        margin-bottom: 12px;
    }

    .contact-description {
        color: #76543B;
        font-size: 13px;
        line-height: 1.9;
        max-width: 650px;
    }

    .contact-section-label {
        color: #9B7655;
        font-size: 10px;
        font-weight: 700;
        letter-spacing: 2px;
        margin-bottom: 15px;
    }

    .contact-card {
        background: rgba(228,213,191,.48);
        border: 1px solid rgba(118,84,59,.22);
        padding: 20px;
        min-height: 125px;
        border-radius: 3px;
    }

    .contact-card-label {
        color: #9B7655;
        font-size: 9px;
        font-weight: 700;
        letter-spacing: 2px;
        margin-bottom: 13px;
    }

    .contact-card-value {
        color: #493326;
        font-family: 'Playfair Display', serif;
        font-size: 17px;
        font-weight: 700;
        overflow-wrap: anywhere;
    }

    .contact-card-note {
        color: #76543B;
        font-size: 10px;
        margin-top: 9px;
    }

    .contact-cta {
        background: #493326;
        color: #F3EBDD;
        padding: 28px;
        margin-top: 30px;
        text-align: center;
    }

    .contact-cta-label {
        color: #D9C2A5;
        font-size: 9px;
        font-weight: 700;
        letter-spacing: 2.5px;
        margin-bottom: 12px;
    }

    .contact-cta-title {
        color: #F3EBDD;
        font-family: 'Playfair Display', serif;
        font-size: clamp(23px, 4vw, 35px);
        font-weight: 700;
        line-height: 1.3;
        margin-bottom: 12px;
    }

    .contact-cta-text {
        color: #E4D5BF;
        font-size: 12px;
        line-height: 1.8;
    }

    .contact-footer {
        display: flex;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 10px;
        border-top: 1px solid #B89573;
        padding-top: 15px;
        margin-top: 35px;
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
    <div class="contact-topline">
        <span>ECONOMICS & BUSINESS RESEARCH</span>
        <span>05 / CONTACT</span>
    </div>

    <div class="contact-heading">
        LET'S CONNECT
    </div>

    <div class="contact-subtitle">
        CONTACT · COLLABORATION · OPPORTUNITIES
    </div>
    """)

    # ==================================================
    # CONTACT INTRODUCTION AND LOGO
    # ==================================================

    st.html("""
    <div class="contact-cover">

        <div class="contact-symbol">
            <svg width="43" height="43" viewBox="0 0 50 50"
                 fill="none" xmlns="http://www.w3.org/2000/svg">

                <path d="M7 40H43" stroke="#76543B"
                      stroke-width="1.5"/>

                <path d="M10 34L20 23L28 29L41 11"
                      stroke="#76543B"
                      stroke-width="2.5"
                      stroke-linecap="round"
                      stroke-linejoin="round"/>

                <circle cx="10" cy="34" r="2.5"
                        fill="#9B7655"/>
                <circle cx="20" cy="23" r="2.5"
                        fill="#9B7655"/>
                <circle cx="28" cy="29" r="2.5"
                        fill="#9B7655"/>
                <circle cx="41" cy="11" r="2.5"
                        fill="#9B7655"/>

                <path d="M35 11H41V17"
                      stroke="#76543B"
                      stroke-width="1.5"
                      stroke-linecap="round"/>
            </svg>
        </div>

        <div class="contact-name">
            Gita Laura Insani
        </div>

        <div class="contact-description">
            Thank you for taking the time to explore my portfolio.

            I am open to opportunities in economic research,
            quantitative analysis, data-driven projects, and
            business research.

            <br><br>

            If my academic background, research interests,
            and analytical experience align with your needs,
            I would be pleased to connect and discuss
            potential opportunities.
        </div>

    </div>
    """)

    # ==================================================
    # CONTACT INFORMATION
    # ==================================================

    st.write("")
    st.write("")

    st.html("""
    <div class="contact-section-label">
        GET IN TOUCH
    </div>
    """)

    col1, col2 = st.columns(2, gap="medium")

    with col1:

        st.html("""
        <div class="contact-card">
            <div class="contact-card-label">
                EMAIL ADDRESS
            </div>
            <div class="contact-card-value">
                gitalaura5mei@gmail.com
            </div>
            <div class="contact-card-note">
                For professional inquiries and collaboration
            </div>
        </div>
        """)

        st.link_button(
            "Send an Email ↗",
            "mailto:gitalaura5mei@gmail.com",
            use_container_width=True
        )

    with col2:

        st.html("""
        <div class="contact-card">
            <div class="contact-card-label">
                PHONE / WHATSAPP
            </div>
            <div class="contact-card-value">
                +62 895-2588-4274
            </div>
            <div class="contact-card-note">
                Available for professional communication
            </div>
        </div>
        """)

        st.link_button(
            "Contact via WhatsApp ↗",
            "https://wa.me/6289525884274",
            use_container_width=True
        )

    # ==================================================
    # LINKEDIN
    # ==================================================

    st.write("")

    st.html("""
    <div class="contact-card">
        <div class="contact-card-label">
            PROFESSIONAL NETWORK
        </div>
        <div class="contact-card-value">
            LinkedIn — Gita Laura Insani
        </div>
        <div class="contact-card-note">
            Connect with me through LinkedIn.
        </div>
    </div>
    """)

    # ==================================================
    # CALL TO ACTION
    # ==================================================

    st.html("""
    <div class="contact-cta">

        <div class="contact-cta-label">
            OPEN TO PROFESSIONAL OPPORTUNITIES
        </div>

        <div class="contact-cta-title">
            Have a Research Project<br>
            or Opportunity in Mind?
        </div>

        <div class="contact-cta-text">
            Whether it is economic research, data analysis,
            business insights, or a professional collaboration,
            I would be happy to hear from you.
        </div>

    </div>

    <div class="contact-footer">
        <span>GITA LAURA INSANI</span>
        <span>05 — CONTACT</span>
        <span>ECONOMICS & BUSINESS RESEARCH</span>
    </div>
    """)

