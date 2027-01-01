# Multi-Modal Cortex

Single-user document search for text PDFs, Word paragraphs, PowerPoint text boxes and spreadsheet values. Use a fresh Python 3.13 environment.

```
python -m pip install -r requirements.txt
python -m unittest
python -m streamlit run app.py --server.address 127.0.0.1
```

Open Cortex Chat and create a workspace. Each workspace stores extracted text in plaintext JSON under workspaces/. Remove its JSON file while the app is stopped to delete the local copy. Legacy FAISS pickle indexes are deliberately unsupported. Reimport original files. Local TF-IDF retrieves excerpts with filenames and passage numbers. Chat history is per session, each search is independent. Scans require separate OCR.

Only enable cloud answers for material you can share with Google. Set GOOGLE_API_KEY and CORTEX_MODEL using secure environment settings. The optional Gemini agent can call an excerpt lookup tool. Verify citations manually. It summarizes retrieved excerpts only. Never deploy this single-user interface on a shared server.

Enable the staged dotenv check with `git config core.hooksPath .githooks`. The example file is a placeholder. Removing a file from the current tree does not revoke credentials or erase history. Rotate any previously committed credentials privately through the provider and review usage.
