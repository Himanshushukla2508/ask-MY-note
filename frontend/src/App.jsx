// App.jsx: The chat page. It sends questions to the backend and shows replies.
import { useState } from "react";

const API_URL = "http://localhost:8000/chat";

// The whole chat screen
export default function App() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);

  // Adds one message to the chat
  function addMessage(message) {
    setMessages((old) => [...old, message]);
  }

  // Sends the question to the backend and shows the answer
  async function sendQuestion(event) {
    event.preventDefault();
    const question = input.trim();
    if (!question || loading) return;

    addMessage({ from: "user", text: question });
    setInput("");
    setLoading(true);

    try {
      const response = await fetch(API_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question }),
      });
      if (!response.ok) throw new Error("Request failed");
      const data = await response.json();
      addMessage({ from: "bot", text: data.answer, tool: data.tool });
    } catch {
      addMessage({ from: "bot", text: "Sorry, I couldn't get a reply. Please try again." });
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="chat">
      <h1>Ask My Notes</h1>

      <div className="messages">
        {messages.map((m, index) => (
          <div key={index} className={`message ${m.from}`}>
            <p>{m.text}</p>
            {m.tool && <small>Tool used: {m.tool}</small>}
          </div>
        ))}
        {loading && <p>Thinking...</p>}
      </div>

      <form onSubmit={sendQuestion}>
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Ask a question"
          maxLength={1000}
        />
        <button disabled={loading}>Send</button>
      </form>
    </div>
  );
}
