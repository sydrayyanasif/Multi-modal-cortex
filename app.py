import streamlit as st

st.set_page_config(page_title="Cortex", layout="wide")


def welcome():
    st.title("Multi-Modal Cortex")
    st.write("Open Cortex Chat to search text from PDF, DOCX, PPTX and XLSX files.")
    st.write(
        "Local search needs no API key. Optional Gemini answers can send your question and retrieved excerpts to Google."
    )
    st.caption("Single-user desktop tool. No OCR, images, audio or video.")


st.navigation(
    [st.Page(welcome, title="Home"), st.Page("chat.py", title="Cortex Chat")]
).run()
