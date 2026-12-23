# Ask My Notes

An agentic RAG (Retrieval-Augmented Generation) chatbot built with React, FastAPI, LangChain, LangGraph, and Groq. Given a user question, the AI agent decides whether to search your local notes, evaluate a math expression with a calculator, or answer directly from general knowledge—and displays which tool it used.

## Tech Stack
- **Frontend:** React (Vite)
- **Backend:** Python, FastAPI, Uvicorn
- **Agent & LLM:** LangChain, LangGraph (`create_agent`), Groq API (`openai/gpt-oss-20b`)
- **RAG:** HuggingFace embeddings (`sentence-transformers/all-MiniLM-L6-v2`), `InMemoryVectorStore`, `notes.txt`

## How It Works (Workflow)

```text
User (Browser) → React (App.jsx) → POST /chat → FastAPI (main.py) → Agent (agent.py) ⇄ Groq LLM
                                                                          │
                                                    ┌─────────────────────┼─────────────────────┐
                                                    ▼                     ▼                     ▼
                                             search_notes            calculator          direct answer
                                           (rag.py + notes.txt)    (safe AST math)       (LLM knowledge)
```

1. **Startup (RAG indexing):** When the backend starts, `rag.py` reads `backend/notes.txt`, splits it into overlapping text chunks (`chunk_size=300`, `chunk_overlap=50`), converts them into vector embeddings with `all-MiniLM-L6-v2`, and stores them in an `InMemoryVectorStore`.
2. **Question submission:** The user types a question in the React UI (`frontend/src/App.jsx`), which sends a `POST http://localhost:8000/chat` JSON request.
3. **Agent routing:** FastAPI (`backend/main.py`) forwards the question to `ask_agent()` in `backend/agent.py`. The Groq-powered agent reads the tool docstrings and chooses:
   - `search_notes`: Retrieves the top 3 matching chunks from `notes.txt` for questions about your notes or study topics.
   - `calculator`: Safely evaluates arithmetic expressions (`+`, `-`, `*`, `/`, `%`, parentheses) via Python's `ast` module without `eval()`.
   - `direct answer`: Answers directly when neither tool is needed (or falls back to general knowledge if the notes don't have the answer).
4. **Response:** The backend returns `{ "answer": "...", "tool": "..." }` to React, which displays the reply and the tool used.

## Folder Structure

```text
ask-my-notes/
├── .gitignore                  # Excludes .env, venv/, __pycache__/, node_modules/, dist/
├── README.md                   # Project overview, workflow, and setup guide
├── backend/
│   ├── .env                    # Secret GROQ_API_KEY (not committed to Git)
│   ├── requirements.txt        # Python dependencies
│   ├── notes.txt               # Your study notes used by the RAG store
│   ├── rag.py                  # Loads notes.txt, chunks text, builds InMemoryVectorStore
│   ├── tools.py                # Defines search_notes and calculator tools
│   ├── agent.py                # Configures Groq LLM and LangGraph/LangChain agent
│   └── main.py                 # FastAPI server with CORS and /chat endpoint
└── frontend/
    ├── index.html              # HTML entry page
    ├── package.json            # Node/React dependencies and scripts
    ├── vite.config.js          # Vite configuration
    └── src/
        ├── main.jsx            # Mounts the React App component
        ├── App.jsx             # Chat UI and fetch() call to /chat
        └── App.css             # Chat page styles
```

## Requirements
- Python 3.10 or newer
- Node.js 20.19+ or 22.12+
- A free Groq API key from https://console.groq.com/keys
- Internet connection (for the Groq API and first-time embedding model download)

## Setup (First Time Only)

### 1. Backend
```powershell
cd backend
python -m venv venv
venv\Scripts\activate          # Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
```

Create `backend/.env` with your Groq key:
```text
GROQ_API_KEY=your_key_here
```

### 2. Frontend
```powershell
cd frontend
npm install
```

## How to Start the Project
Use two terminals, both starting in the `ask-my-notes` folder.

**Terminal 1 (Backend):**
```powershell
cd backend
venv\Scripts\activate          # Mac/Linux: source venv/bin/activate
uvicorn main:app --reload
```
Wait until you see `Application startup complete.` (API docs are available at http://localhost:8000/docs).

**Terminal 2 (Frontend):**
```powershell
cd frontend
npm run dev
```
Open **http://localhost:5173** in your browser.

## Test Questions
| Question | Expected tool |
|---|---|
| What is 2NF according to my notes? | `search_notes` |
| What is 45 * 12? | `calculator` |
| What is Python? | `direct answer` |

## Common Problems
| Problem | Fix |
|---|---|
| `ModuleNotFoundError` | Activate `venv`, then run `pip install -r requirements.txt` |
| Invalid or missing API key | Check `GROQ_API_KEY=...` in `backend/.env`, then restart the backend |
| "Couldn't get a reply" | Make sure the backend is running on port 8000 and check its terminal |
| First start is slow | The `all-MiniLM-L6-v2` embedding model is downloading |
| New notes not found | Restart the backend after editing `backend/notes.txt` |

## Limitations
- No chat memory: each question is answered independently.
- Notes are re-embedded in memory every time the backend starts.
