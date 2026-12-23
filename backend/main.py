"""
main.py: The FastAPI server. It receives questions from React
on /chat and sends back the agent's answer.
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from agent import ask_agent

app = FastAPI(title="Ask My Notes")

# Allows the React app to call this server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# Shape of the request sent by React
class Question(BaseModel):
    question: str = Field(min_length=1, max_length=1000)


# Handles one chat question
@app.post("/chat")
def chat(data: Question):
    try:
        answer, tool_used = ask_agent(data.question)
        return {"answer": answer, "tool": tool_used}
    except Exception as error:
        print("Error:", error)  # full details stay in the terminal
        raise HTTPException(500, "Sorry, something went wrong. Please try again.")
