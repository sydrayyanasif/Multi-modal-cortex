Multi-Modal Cortex 🧠

An intelligent document Q&A system that allows you to chat with your documents (PDF, Word, PowerPoint, Excel) using the power of Google Gemini and Langchain.

Key Features

Multi-Format Support: Upload and process various document types including .pdf, .docx, .pptx, and .xlsx.

Intelligent Q&A: Ask complex questions about your documents and get accurate, context-aware answers.

AI-Powered Summarization: The built-in AI agent can summarize entire documents on command.

Persistent Workspaces: Create, save, and load different "workspaces" for your projects, so you don't have to re-process files every time.

100% Free Tier: Built entirely on free-tier APIs (Google Gemini) and local, open-source models (Hugging Face), making it completely free to run.

Tech Stack

Frontend: Streamlit

Backend & Orchestration: Langchain

LLM (AI Brain): Google Gemini 1.5 Pro

Embeddings (Text Understanding): Hugging Face Sentence Transformers (all-MiniLM-L6-v2)

Vector Store (Memory): FAISS (Facebook AI Similarity Search)

File Processing: PyMuPDF, python-docx, python-pptx, pandas

How It Works (Architecture)
The application follows a Retrieval-Augmented Generation (RAG) architecture:

File Upload & Data Extraction: The user uploads documents. The system extracts raw text from them.

Chunking: The extracted text is divided into smaller, manageable chunks.

Embedding: Each chunk is converted into a numerical vector (embedding) using a local Hugging Face model.

Vector Store: These embeddings are stored and indexed in a FAISS vector store, creating a searchable knowledge base.

User Query & Agent: When the user asks a question, the Langchain agent uses the vector store to retrieve the most relevant chunks of text.

Generation: The retrieved chunks (context) and the user's question are sent to the Google Gemini model, which generates a final, accurate answer.

Getting Started
Follow these steps to set up and run the project on your local machine.

Prerequisites

Python 3.8+

Git

Installation & Setup

Clone the repository:
git clone <your-repository-link>
cd multimodal_cortex

Create a virtual environment:
python -m venv myenv

On Windows

myenv\Scripts\activate



Install the required libraries:
pip install -r requirements.txt

Set up API Keys:

Rename the .env.example file to .env.

Open the .env file and add your Google AI API Key.

Run the application:
streamlit run app.py

The application will open in your web browser.



Ek intelligent document Q&A system jo aapko Google Gemini aur Langchain ki power se apne documents (PDF, Word, PowerPoint, Excel) ke saath 'baat' karne deta hai.

Mukhya Features (Key Features)

Multi-Format Support: Alag-alag tarah ke documents jaise .pdf, .docx, .pptx, aur .xlsx upload aur process karein.

Intelligent Sawaal-Jawaab: Apne documents ke baare mein mushkil sawaal poochein aur sahi, context ke saath jawab paayein.

AI se Summarization: Built-in AI agent command dene par poore document ki summary bana sakta hai.

Persistent Workspaces (Project Memory): Apne alag-alag projects ke liye "workspaces" banayein, save karein aur load karein, taaki aapko har baar files process na karni pade.

100% Free Tier: Poori tarah se free-tier APIs (Google Gemini) aur local, open-source models (Hugging Face) par bana hai, isliye ise chalana bilkul free hai.

Tech Stack (Kaunsi Technology Use Hui Hai)

Frontend: Streamlit

Backend aur Logic: Langchain

LLM (AI Dimaag): Google Gemini 1.5 Pro

Embeddings (Text ko Samajhna): Hugging Face Sentence Transformers (all-MiniLM-L6-v2)

Vector Store (Memory): FAISS (Facebook AI Similarity Search)

File Processing: PyMuPDF, python-docx, python-pptx, pandas

Yeh Kaam Kaise Karta Hai? (Architecture)
Application Retrieval-Augmented Generation (RAG) architecture par kaam karti hai:

File Upload aur Data Extraction: User documents upload karta hai. System unse text nikalta hai.

Chunking: Nikale gaye text ko chote-chote hisso (chunks) mein toda jaata hai.

Embedding: Har chunk ko ek local Hugging Face model ka use karke numbers (vectors) mein convert kiya jaata hai.

Vector Store: In vectors ko FAISS vector store mein save kiya jaata hai, jo ek searchable knowledge base ban jaata hai.

User ka Sawaal aur Agent: Jab user ek sawaal poochta hai, to Langchain agent vector store ka use karke sabse relevant text chunks dhoondta hai.

Jawaab Banana (Generation): Dhoonde gaye chunks (context) aur user ke sawaal ko Google Gemini model ko bheja jaata hai, jo final, sahi jawaab banata hai.

Shuru Kaise Karein (Getting Started)
In steps ko follow karke project ko apne local machine par set up aur run karein.

Zaroori Cheezein (Prerequisites)

Python 3.8+

Git

Installation aur Setup

Repository ko clone karein:
git clone <your-repository-link>
cd multimodal_cortex

Ek virtual environment banayein:
python -m venv myenv

Windows par

myenv\Scripts\activate

Mac/Linux par

source myenv/bin/activate

Zaroori libraries install karein:
pip install -r requirements.txt

API Keys set up karein:

.env.example file ka naam badal kar .env karein.

.env file ko kholein aur usmein apni Google AI API Key daalein.

Application ko run karein:
streamlit run app.py

Application aapke web browser mein khul jaayegi.
