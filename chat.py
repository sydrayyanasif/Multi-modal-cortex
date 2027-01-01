import os
import streamlit as st
from workspace_manager import get_workspaces, save_workspace, load_workspace
from data_processor import passages
from agent_handler import search, answer

st.title("Cortex Chat")
st.caption("Local JSON workspaces persist on this computer. Only open files you trust.")
name = st.text_input("New workspace")
files = st.file_uploader(
    "Add files (up to 10 MB each)",
    type=["pdf", "docx", "pptx", "xlsx"],
    accept_multiple_files=True,
)
if st.button("Save workspace"):
    try:
        save_workspace(name, passages(files))
        st.session_state.current = name
    except FileExistsError:
        st.error("Choose another workspace name.")
    except ValueError as e:
        st.error(str(e))
    except Exception:
        st.error("Could not read one of the documents or save the workspace.")
selected = st.selectbox("Open workspace", get_workspaces(), key="current")
if selected:
    try:
        chunks = load_workspace(selected)
    except Exception:
        st.error("Unable to read this local workspace.")
        st.stop()
    history = st.session_state.setdefault("chat:" + selected, [])
    cloud = st.checkbox(
        "Send this question and matching excerpts to Gemini for an answer or excerpt summary",
        key="consent:" + selected,
    )
    for role, text in history:
        st.chat_message(role).write(text)
    if query := st.chat_input("Search documents"):
        try:
            if cloud:
                from langchain_google_genai import ChatGoogleGenerativeAI

                if not os.getenv("GOOGLE_API_KEY") or not os.getenv("CORTEX_MODEL"):
                    st.error(
                        "Set GOOGLE_API_KEY and CORTEX_MODEL in your launch environment."
                    )
                    st.stop()
                result = answer(
                    chunks,
                    query,
                    ChatGoogleGenerativeAI(
                        model=os.environ["CORTEX_MODEL"], temperature=0
                    ),
                )
            else:
                result = "\n\n".join(search(chunks, query)) or "No matching excerpts."
        except Exception:
            st.error(
                "Query failed. Check your model settings or switch to local search."
            )
        else:
            history.extend([("user", query), ("assistant", result)])
            st.rerun()
