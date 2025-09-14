import os
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

# Workspaces save karne ke liye directory
WORKSPACE_DIR = "workspaces"
os.makedirs(WORKSPACE_DIR, exist_ok=True)

# Embedding model ko globally define kar rahe hain taaki consistent rahe
EMBEDDING_MODEL = HuggingFaceEmbeddings(model_name="all-miniLM-L6-v2")

def get_workspaces():
    """Workspaces folder se sabhi available projects ki list deta hai."""
    return [d for d in os.listdir(WORKSPACE_DIR) if os.path.isdir(os.path.join(WORKSPACE_DIR, d))]

def save_workspace(workspace_name, vectorstore):
    """Naye workspace ko computer par save karta hai."""
    if not workspace_name:
        return False, "Workspace name cannot be empty."
    
    workspace_path = os.path.join(WORKSPACE_DIR, workspace_name)
    os.makedirs(workspace_path, exist_ok=True)
    
    # Vector store (humari library) ko save karte hain
    vectorstore.save_local(os.path.join(workspace_path, "vectorstore_faiss"))
    return True, f"Workspace '{workspace_name}' saved successfully."

def load_workspace(workspace_name):
    """Purane, saved workspace ko load karta hai."""
    workspace_path = os.path.join(WORKSPACE_DIR, workspace_name, "vectorstore_faiss")
    if not os.path.exists(workspace_path):
        return None
    
    # Same embedding model use karke vector store ko load karte hain
    vectorstore = FAISS.load_local(workspace_path, EMBEDDING_MODEL, allow_dangerous_deserialization=True)
    return vectorstore