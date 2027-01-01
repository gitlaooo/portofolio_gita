
# ==================================================
# HOME — PORTFOLIO COVER
# ==================================================

if selected == "Home":

    st.markdown("""
    <style>
        .block-container {
            padding-top: 1rem;
            padding-bottom: 1rem;
            max-width: 1500px;
        }
    </style>
    """, unsafe_allow_html=True)

    st.image(
        "cover.png",
        use_container_width=True
    )
