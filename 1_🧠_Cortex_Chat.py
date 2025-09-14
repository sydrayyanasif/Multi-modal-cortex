import streamlit as st
from src.workspace_manager import get_workspaces, save_workspace, load_workspace
from src.data_processor import process_files_for_workspace
from src.agent_handler import get_agent
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from src.workspace_manager import EMBEDDING_MODEL # Global embedding model ko import karna

st.set_page_config(page_title="Cortex Chat", layout="wide")
st.title("🧠 Cortex Chat Interface")

# App ki memory (session state) ko initialize karna
if "agent_executor" not in st.session_state:
    st.session_state.agent_executor = None
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Sidebar (left side ka menu)
with st.sidebar:
    st.header("Workspaces")
    
    # Purane workspace ko select karne ke liye dropdown
    workspaces = get_workspaces()
    selected_workspace = st.selectbox("Select a Workspace", options=workspaces, index=None, placeholder="Choose an option")

    # Workspace load karne ka button
    if st.button("Load Workspace"):
        if selected_workspace:
            with st.spinner(f"Loading {selected_workspace}..."):
                vectorstore = load_workspace(selected_workspace)
                st.session_state.agent_executor = get_agent(vectorstore)
                st.session_state.chat_history = [] # Naye workspace ke liye history clear karna
                st.success(f"Workspace '{selected_workspace}' loaded!")

    st.divider()
    
    # Naya workspace banane ka section
    st.subheader("Create a New Workspace")
    new_workspace_name = st.text_input("New Workspace Name")
    uploaded_files = st.file_uploader(
        "Upload Files",
        accept_multiple_files=True,
        type=['pdf', 'docx', 'pptx', 'xlsx'] # Supported file types
    )
    
    # Files process karne ka button
    if st.button("Create and Process"):
        if new_workspace_name and uploaded_files:
            with st.spinner("Processing files... This may take time..."):
                # Step 1: Sabhi files se text nikalna
                raw_text = process_files_for_workspace(uploaded_files)
                # Step 2: Text ko chote-chote hisso (chunks) mein todna
                text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
                chunks = text_splitter.split_text(raw_text)
                # Step 3: Chunks se vector store (library) banana
                vectorstore = FAISS.from_texts(texts=chunks, embedding=EMBEDDING_MODEL)
                # Step 4: Naye workspace ko save karna
                save_workspace(new_workspace_name, vectorstore)
                # Step 5: Naye agent ko load karna
                st.session_state.agent_executor = get_agent(vectorstore)
                st.session_state.chat_history = []
                st.success(f"Workspace '{new_workspace_name}' created and loaded!")

# Main Chat ka area
if st.session_state.agent_executor:
    # Purane messages ko display karna
    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    # User se naya input lena
    user_input = st.chat_input("Ask a question, ask for a summary...")
    if user_input:
        st.chat_message("user").write(user_input)
        
        with st.spinner("Cortex is thinking..."):
            # Agent ko user ka input bhejna
            response = st.session_state.agent_executor.invoke({
                "input": user_input,
                "chat_history": st.session_state.chat_history
            })
            
            # Conversation ko history mein add karna
            st.session_state.chat_history.append({"role": "user", "content": user_input})
            st.session_state.chat_history.append({"role": "assistant", "content": response['output']})
            
            # AI ka response display karna
            st.chat_message("assistant").write(response['output'])
else:
    st.info("Please load or create a workspace from the sidebar to start.")