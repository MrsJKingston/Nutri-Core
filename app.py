from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="NUTRI-CORE // Pixel Farm Lab",
    layout="wide",
    initial_sidebar_state="collapsed"
)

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

base_dir = Path(__file__).parent
html_files = sorted(base_dir.glob("*.html"))

if not html_files:
    st.error("File .html tidak ditemukan di folder yang sama dengan app.py.")
    st.write("Daftar file/folder yang ada:", [p.name for p in base_dir.iterdir()])
    st.stop()

# Pakai index.html jika ada, jika tidak pakai file .html pertama yang ditemukan
html_path = next((p for p in html_files if p.name.lower() == "index.html"), html_files[0])
html_code = html_path.read_text(encoding="utf-8")

components.html(html_code, height=900, scrolling=True)
