"""
agent.py: Connects to the Groq LLM and builds the agent that
chooses between note search, calculator and a direct answer.
"""
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_groq import ChatGroq

from tools import calculator, search_notes

# Reads GROQ_API_KEY from .env
load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0, timeout=20, max_retries=1)

PROMPT = """You are a helpful study assistant.
Use search_notes for questions about the user's notes or study topics.
Use calculator for arithmetic.
Otherwise answer directly.
If the notes do not contain the answer, say so, then answer from general knowledge.
Keep answers short and in plain text."""

agent = create_agent(llm, tools=[search_notes, calculator], system_prompt=PROMPT)


# Sends the question to the agent and returns the answer and tool used
def ask_agent(question):
    result = agent.invoke(
        {"messages": [{"role": "user", "content": question}]},
        config={"recursion_limit": 10},
    )
    messages = result["messages"]
    used = [m.name for m in messages if m.type == "tool"]
    tool_used = ", ".join(dict.fromkeys(used)) or "direct answer"
    return messages[-1].content, tool_used
