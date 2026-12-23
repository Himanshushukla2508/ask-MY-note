# Ask My Notes

An agentic RAG chatbot. It decides whether to search your notes, use a calculator or answer directly, and shows which tool it used.

## Tech stack
- Frontend: React (Vite)
- Backend: Python, FastAPI
- AI: LangChain, LangGraph, Groq API
- RAG: HuggingFace embeddings, InMemoryVectorStore, notes.txt

## Workflow
User → React → FastAPI → Agent ⇄ LLM (Groq)
The agent can call Note search or Calculator, then the answer goes back to React.

## Requirements
- Python 3.10 or newer
- Node.js 20.19+ or 22.12+
- A free Groq API key from https://console.groq.com/keys
- Internet connection

## Setup (first time only)

### 1. Backend
```
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```
On Mac/Linux, activate with `source venv/bin/activate`.

Create `backend/.env` with:
```
GROQ_API_KEY=your_key_here
```

### 2. Frontend
```
cd frontend
npm install
```

## Run the project
Use two terminals, both starting in the `ask-my-notes` folder.

Terminal 1:
```
cd backend
venv\Scripts\activate
uvicorn main:app --reload
```

Terminal 2:
```
cd frontend
npm run dev
```
Open http://localhost:5173

## Test questions
| Question | Expected tool |
|---|---|
| What is 2NF according to my notes? | search_notes |
| What is 45 * 12? | calculator |
| What is Python? | direct answer |

## Common problems
| Problem | Fix |
|---|---|
| `ModuleNotFoundError` | Activate venv, then run `pip install -r requirements.txt` |
| Invalid API key | Check `backend/.env`, then restart the backend |
| "Couldn't get a reply" | Check that the backend is running and read its terminal |
| First start is slow | The embedding model is downloading |
| New notes not found | Restart the backend after editing `notes.txt` |

## Limitations
- No chat memory: each question is answered on its own.
- Notes are re-embedded every time the server starts.
