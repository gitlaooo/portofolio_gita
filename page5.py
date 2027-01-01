
import streamlit as st
import urllib.parse

# ==================================================
# PAGE 5 — CONTACT & OPPORTUNITIES
# ==================================================

def show():

    EMAIL = "gitalaura5mei@gmail.com"
    PHONE = "6289525884274"

    LINKEDIN_URL = (
        "https://www.linkedin.com/in/"
        "gita-laura-insani-32419841a/"
    )

    GMAIL_URL = (
        "https://mail.google.com/mail/?view=cm&fs=1&to="
        + urllib.parse.quote(EMAIL)
    )

    WHATSAPP_URL = f"https://wa.me/{PHONE}"

    # ==================================================
    # EDITORIAL STYLE
    # ==================================================

    st.html("""
    <style>

    .contact-topline {
        display:flex;
        justify-content:space-between;
        align-items:center;
        color:#76543B;
        font-size:10px;
        font-weight:700;
        letter-spacing:2px;
        padding:8px 0 18px;
    }

    .contact-heading {
        font-family:'Playfair Display',serif;
        font-size:clamp(45px,7vw,76px);
        line-height:1.05;
        letter-spacing:-2px;
        color:#493326;
        font-weight:800;
        margin-bottom:12px;
    }

    .contact-subtitle {
        color:#9B7655;
        font-size:10px;
        font-weight:700;
        letter-spacing:3px;
        margin-bottom:30px;
    }

    .contact-cover {
        background:linear-gradient(
            135deg,
            rgba(228,213,191,.85),
            rgba(243,235,221,.98)
        );
        border:1px solid rgba(118,84,59,.25);
        padding:35px;
    }

    .contact-symbol {
        width:68px;
        height:68px;
        border:1px solid #9B7655;
        border-radius:50%;
        display:flex;
        align-items:center;
        justify-content:center;
        margin-bottom:22px;
        color:#76543B;
        font-family:'Playfair Display',serif;
        font-size:27px;
        font-weight:700;
    }

    .contact-name {
        font-family:'Playfair Display',serif;
        font-size:clamp(28px,4vw,42px);
        color:#493326;
        font-weight:700;
        margin-bottom:12px;
    }

    .contact-description {
        color:#76543B;
        font-size:13px;
        line-height:1.9;
        max-width:700px;
        text-align:justify;
    }

    .contact-label {
        color:#9B7655;
        font-size:10px;
        font-weight:700;
        letter-spacing:2.5px;
        margin:32px 0 16px;
    }

    .social-card {
        background:rgba(228,213,191,.48);
        border:1px solid rgba(118,84,59,.25);
        padding:23px 13px;
        min-height:165px;
        text-align:center;
        border-radius:4px;
    }

    .social-card-title {
        font-family:'Playfair Display',serif;
        font-size:18px;
        font-weight:700;
        color:#493326;
        margin-top:13px;
    }

    .social-card-desc {
        color:#76543B;
        font-size:10px;
        line-height:1.7;
        margin-top:7px;
    }

    .social-icon {
        width:46px;
        height:46px;
        object-fit:contain;
    }

    .contact-cta {
        background:#493326;
        color:#F3EBDD;
        padding:32px 22px;
        margin-top:32px;
        text-align:center;
    }

    .contact-cta-label {
        color:#D9C2A5;
        font-size:9px;
        font-weight:700;
        letter-spacing:2.5px;
        margin-bottom:12px;
    }

    .contact-cta-title {
        color:#F3EBDD;
        font-family:'Playfair Display',serif;
        font-size:clamp(23px,4vw,35px);
        font-weight:700;
        line-height:1.35;
        margin-bottom:12px;
    }

    .contact-cta-text {
        color:#E4D5BF;
        font-size:12px;
        line-height:1.8;
    }

    .contact-footer {
        display:flex;
        justify-content:space-between;
        flex-wrap:wrap;
        gap:10px;
        border-top:1px solid #B89573;
        padding-top:15px;
        margin-top:35px;
        color:#76543B;
        font-size:9px;
        letter-spacing:1.5px;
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
    # INTRODUCTION
    # ==================================================

    st.html("""
    <div class="contact-cover">

        <div class="contact-symbol">
            GL
        </div>

        <div class="contact-name">
            Gita Laura Insani
        </div>

        <div class="contact-description">
            Thank you for taking the time to explore my portfolio.

            I am open to professional opportunities in economic
            research, quantitative analysis, data-driven projects,
            and business research.

            <br><br>

            If my academic background, research interests,
            and analytical experience align with your needs,
            I would be pleased to connect and discuss
            potential opportunities.
        </div>

    </div>
    """)

    # ==================================================
    # SOCIAL CONTACT
    # ==================================================

    st.html("""
    <div class="contact-label">
        CONNECT WITH ME
    </div>
    """)

    # Gmail logo
    gmail_svg = """
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48">
      <path fill="#4285F4" d="M5 12v25h7V19z"/>
      <path fill="#34A853" d="M36 19v18h7V12z"/>
      <path fill="#EA4335" d="M5 12l19 15 5-5L10 9z"/>
      <path fill="#C5221F" d="M43 12L24 27l-5-5L38 9z"/>
      <path fill="#FBBC04" d="M5 12l7 7v-8z"/>
      <path fill="#4285F4" d="M36 11v8l7-7z"/>
    </svg>
    """

    # LinkedIn logo
    linkedin_svg = """
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48">
      <rect x="3" y="3" width="42" height="42" rx="7" fill="#0A66C2"/>
      <path fill="#fff" d="M12 19h6v18h-6zm3-9a3.5 3.5 0 110 7 3.5 3.5 0 010-7zm7 9h6v2.5c1-2 3-3 5.5-3 6 0 7.5 4 7.5 9V37h-6v-8.5c0-2.5 0-5-3-5s-3.5 2.5-3.5 5V37h-6.5z"/>
    </svg>
    """

    # WhatsApp logo
    whatsapp_svg = """
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48">
      <path fill="#25D366" d="M24 3a20 20 0 00-17 30l-3 11 11-3A21 21 0 1024 3z"/>
      <path fill="#fff" d="M35 30c-.5 2-3 4-5 4-2 0-5-1-8-3-5-3-8-8-8-11 0-2 1-4 3-5 1-1 2 0 3 2l2 3c0 1-1 2-2 3 1 2 3 4 5 5l2-2c1-1 2-1 3 0l3 2c1 1 1 1 0 2z"/>
    </svg>
    """

    # ==================================================
    # THREE INTERACTIVE CARDS
    # ==================================================

    col1, col2, col3 = st.columns(3, gap="medium")

    with col1:

        st.html(f"""
        <div class="social-card">
            <img class="social-icon"
            src="data:image/svg+xml,{urllib.parse.quote(gmail_svg)}">

            <div class="social-card-title">
                Gmail
            </div>

            <div class="social-card-desc">
                Professional inquiries
                <br>
                and email communication
            </div>
        </div>
        """)

        st.link_button(
            "Send Email ↗",
            GMAIL_URL,
            use_container_width=True
        )

    with col2:

        st.html(f"""
        <div class="social-card">
            <img class="social-icon"
            src="data:image/svg+xml,{urllib.parse.quote(linkedin_svg)}">

            <div class="social-card-title">
                LinkedIn
            </div>

            <div class="social-card-desc">
                Professional networking
                <br>
                and career opportunities
            </div>
        </div>
        """)

        st.link_button(
            "Visit My LinkedIn ↗",
            LINKEDIN_URL,
            use_container_width=True
        )

    with col3:

        st.html(f"""
        <div class="social-card">
            <img class="social-icon"
            src="data:image/svg+xml,{urllib.parse.quote(whatsapp_svg)}">

            <div class="social-card-title">
                WhatsApp
            </div>

            <div class="social-card-desc">
                Direct communication
                <br>
                and professional contact
            </div>
        </div>
        """)

        st.link_button(
            "Chat on WhatsApp ↗",
            WHATSAPP_URL,
            use_container_width=True
        )

    # ==================================================
    # CALL TO ACTION
    # ==================================================

    st.html("""
    <div class="contact-cta">

        <div class="contact-cta-label">
            OPEN TO PROFESSIONAL OPPORTUNITIES
        </div>

        <div class="contact-cta-title">
            Have a Research Project
            <br>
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
