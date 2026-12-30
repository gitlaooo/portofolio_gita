import streamlit as st

st.set_page_config(
    page_title="Gita Laura Insani | Portfolio",
    page_icon="📊",
    layout="wide"
)

st.title("Gita Laura Insani")

st.subheader(
    "Economics & Business Research Portfolio"
)

st.write(
    """
    Welcome to my portfolio!

    I am a Development Economics student
    interested in economic research,
    business analysis, and data analytics.
    """
)

st.divider()

st.header("Explore My Portfolio")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("GPA", "3.78 / 4.00")

with col2:
    st.metric("Major", "Development Economics")

with col3:
    st.metric("University", "Trisakti")

st.info(
    "Turning Economic Data into Meaningful Insights."
)
