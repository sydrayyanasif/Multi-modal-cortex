import streamlit as st

st.set_page_config(
    page_title="Multi-Modal Cortex",
    page_icon="🧠",
    layout="wide"
)

def load_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

load_css('style.css')

st.title("🧠 Welcome to Multi-Modal Cortex")
st.subheader("Powered by Google Gemini & Local AI")
st.markdown("""
    This is an advanced AI system to process and chat with any file. You can create different 'workspaces', upload any file format (PDF, DOCX, Audio, Video), and our AI will even analyze the images within your documents.

    **This entire project runs on free-tier APIs and local models!**

    **👈 Select 'Cortex Chat' from the sidebar to begin!**
""")