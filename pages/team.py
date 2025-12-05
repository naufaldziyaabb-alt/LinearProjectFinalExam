import streamlit as st

# 💙 Blue CSS Style
blue_style = """
<style>
/* Page background */
.main {
    background-color: #e8f1ff !important;
}

/* Title color */
h1 {
    color: #1f4e9e !important;
    font-weight: 900;
}

/* Team card */
.team-card {
    background-color: #d9e7ff;
    border-radius: 15px;
    padding: 18px;
    margin-bottom: 25px;
    box-shadow: 0px 4px 10px rgba(63, 126, 255, 0.25);
    border-left: 5px solid #1f6bff;
}

/* Name */
.team-name {
    font-size: 22px;
    font-weight: 800;
    color: #154c9c;
}

/* Role */
.team-role {
    font-size: 16px;
    color: #003d8a;
    font-weight: 600;
}
</style>
"""

st.markdown(blue_style, unsafe_allow_html=True)

def run():
    st.title("💙 Meet Our Team 🚀")

    members = [
        ("Naufal Dziyaab Dhaifullah", "Make Coding and Report", "assets/naufal.png"),
        ("Sefo Ulandika", "Make Streamlit Application", "assets/sefo.png"),
        ("Anova Defiano", "Make Streamlit Application", "assets/anova.png"),
        ("Wilfridus Pascal Tangketasik", "Make Report", "assets/wilfridus.png")
    ]

    for name, role, photo in members:
        st.markdown("<div class='team-card'>", unsafe_allow_html=True)

        col1, col2 = st.columns([1, 2])

        with col1:
            st.image(photo, width=160)

        with col2:
            st.markdown(f"<div class='team-name'>⭐ {name}</div>", unsafe_allow_html=True)
            st.markdown(f"<div class='team-role'>💼 {role}</div>", unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)
