from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="NUTRI-CORE // Pixel Farm Lab",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Hilangkan ruang kosong dan header bawaan Streamlit agar tampil penuh
st.markdown(
    """
    <style>
        .block-container {
            padding: 0 !important;
            max-width: 100% !important;
        }
        header, footer, #MainMenu {
            visibility: hidden;
            height: 0;
        }
        iframe {
            width: 100% !important;
            height: 100vh !important;
            border: none !important;
            display: block;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# Baca dan tampilkan file HTML
html_path = Path(__file__).parent / "index.html"
html_code = html_path.read_text(encoding="utf-8")

components.html(html_code, height=900, scrolling=True)
