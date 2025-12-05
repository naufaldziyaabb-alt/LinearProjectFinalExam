import streamlit as st
import pages.convolution_tools as conv_tools
import pages.matrix_tools as matrix_tools
import pages.team as team

# --- Session State for Language & Theme ---
if "lang" not in st.session_state:
    st.session_state.lang = "ID"

if "theme" not in st.session_state:
    st.session_state.theme = "Light"


# --- Theme Styling ---
def apply_theme():
    if st.session_state.theme == "Light":
        style = """
        <style>
        body { background-color: #f2f7ff; }
        section.main > div.block-container { padding-top: 1rem; }
        h1, h2, h3 { color: #1a4fb7; font-weight: 800; }
        .stButton>button { background-color: #3b82f6; color: white; border-radius: 10px; }
        [data-testid="stSidebar"] { background-color: #e5efff; }
        .stAlert { background-color: #e8f1ff; border-left: 5px solid #3b82f6; }
        </style>
        """
    else:  # Dark theme
        style = """
        <style>
        body { background-color: #0f172a; color: #ffffff; }
        h1, h2, h3 { color: #60a5fa; }
        [data-testid="stSidebar"] { background-color: #1e293b; color:white; }
        .stButton>button { background-color: #2563eb; color: white; border-radius: 10px; }
        .stAlert { background-color: #1e293b; border-left: 5px solid #2563eb; color:white; }
        </style>
        """
    st.markdown(style, unsafe_allow_html=True)

apply_theme()

# --- TOP BAR Settings ---
with st.sidebar:
    st.subheader("⚙ Settings")

    st.session_state.lang = st.selectbox("Language:", ["ID", "EN"])
    st.session_state.theme = st.selectbox("Theme:", ["Light", "Dark"])

# --- Translations ---
TEXT = {
    "ID": {
        "title": "💗 Image Processing & Matrix Tools — Final Project",
        "welcome": "Selamat datang! Gunakan sidebar untuk berpindah halaman.",
        "desc": """
        Aplikasi ini:
        - berjalan tanpa OpenCV (kompatibel Streamlit Cloud)  
        - punya fitur background removal  
        - mendukung custom kernel, cartoon, histogram, pixel inspector, dll.
        """,
        "menu": ["🏠 Home", "🖼 Convolution / Image Tools", "📐 Matrix Tools", "👥 Team Members"],
        "error_conv": "Terjadi error di Convolution Tools: ",
        "error_matrix": "Terjadi error di Matrix Tools: ",
    },
    "EN": {
        "title": "💗 Image Processing & Matrix Tools — Final Project",
        "welcome": "Welcome! Use the sidebar to navigate the pages.",
        "desc": """
        This app:
        - runs without OpenCV (Streamlit Cloud compatible)  
        - includes background removal  
        - supports custom kernels, cartoon effects, histogram, pixel inspector, etc.
        """,
        "menu": ["🏠 Home", "🖼 Convolution / Image Tools", "📐 Matrix Tools", "👥 Team Members"],
        "error_conv": "Error in Convolution Tools: ",
        "error_matrix": "Error in Matrix Tools: ",
    }
}

T = TEXT[st.session_state.lang]

# --- Sidebar Navigation ---
choice = st.sidebar.selectbox("Go to:", T["menu"])

# --- Pages ---
if choice == "🏠 Home":
    st.markdown(f"<h1>{T['title']}</h1>", unsafe_allow_html=True)
    st.write(T["welcome"])
    st.write(T["desc"])
    st.info("Tip: Upload image in Convolution Tools page to try all features ✨")

elif choice == "🖼 Convolution / Image Tools":
    try:
        conv_tools.run()
    except Exception as e:
        st.error(T["error_conv"] + str(e))

elif choice == "📐 Matrix Tools":
    try:
        matrix_tools.run()
    except Exception as e:
        st.error(T["error_matrix"] + str(e))

elif choice == "👥 Team Members":
    try:
        team.run()
    except Exception as e:
        st.error("Error in Team Page: " + str(e))

# --- Footer ---
st.markdown("---")
st.markdown(
    "<small style='color:#6b6b6b'</small>",
    unsafe_allow_html=True
)