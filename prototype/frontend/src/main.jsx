import React, { useEffect, useRef, useState } from "react";
import { createRoot } from "react-dom/client";

import EvaluationDashboard from "./EvaluationDashboard";
import "./chat.css";

const suggestions = [
  "I need my account statement",
  "What are fixed deposits?",
  "I disagree with a charge on my statement",
  "Talk to a human",
];

function App() {
  const [status, setStatus] = useState("Backend connection unchecked.");
  const [checking, setChecking] = useState(false);
  const [message, setMessage] = useState("");
  const [turns, setTurns] = useState([]);
  const [sending, setSending] = useState(false);
  const [chatError, setChatError] = useState("");
  const [context, setContext] = useState(null);
  const transcript = useRef(null);
  const composer = useRef(null);

  useEffect(() => {
    if (transcript.current) {
      transcript.current.scrollTop = transcript.current.scrollHeight;
    }
  }, [turns, sending]);

  async function sendMessage(event) {
    event.preventDefault();
    const text = message.trim();
    if (!text || sending) return;

    setSending(true);
    setChatError("");
    try {
      const response = await fetch("/api/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: text, context }),
        signal: AbortSignal.timeout(30000),
      });
      if (!response.ok) throw new Error("Chat request failed");
      const { reply, context: nextContext, download_url } = await response.json();
      setContext(nextContext);
      setTurns((previous) => [...previous, { message: text, reply, download_url }]);
      setMessage("");
    } catch (error) {
      setChatError(
        error.name === "TimeoutError"
          ? "NexAssist took too long to reply. Please try again."
          : "Could not get a reply. Check the backend and try again.",
      );
    } finally {
      setSending(false);
    }
  }

  async function checkBackend() {
    setChecking(true);
    setStatus("Checking backend…");
    try {
      const response = await fetch("/health", {
        cache: "no-store",
        signal: AbortSignal.timeout(5000),
      });
      if (!response.ok || (await response.json()).status !== "ok") {
        throw new Error("Unexpected health response");
      }
      setStatus("Backend connected.");
    } catch {
      setStatus("Backend unavailable. Start FastAPI on port 8000 and retry.");
    } finally {
      setChecking(false);
    }
  }

  return (
    <main className="chat-shell">
      <header className="chat-header">
        <div>
          <span className="bank-name">NexBank</span>
          <h1>NexAssist</h1>
        </div>
        <nav>
          <a href="/evaluation" target="_blank" rel="noopener noreferrer">
            Case evaluation
          </a>
        </nav>
      </header>
      <div className="connection">
        <button type="button" onClick={checkBackend} disabled={checking}>
          Check backend connection
        </button>
        <p role="status">{status}</p>
      </div>
      <section className="chat-panel" aria-label="Chat">
        <div
          className="transcript"
          ref={transcript}
          role="log"
          aria-label="Conversation"
        >
          {turns.length === 0 && (
            <div className="welcome">
              <h2>How can I help you today?</h2>
              <div className="suggestions">
                {suggestions.map((suggestion) => (
                  <button
                    key={suggestion}
                    type="button"
                    disabled={sending}
                    onClick={() => {
                      setMessage(suggestion);
                      composer.current?.focus();
                    }}
                  >
                    {suggestion}
                  </button>
                ))}
              </div>
            </div>
          )}
          {turns.map((turn, index) => (
            <div className="turn" key={index}>
              <div className="bubble customer">
                <strong>You</strong>
                <p>{turn.message}</p>
              </div>
              <div className="bubble assistant">
                <strong>NexAssist</strong>
                <p>{turn.reply}</p>
                {turn.download_url && (
                  <a href={turn.download_url} download>Download statement</a>
                )}
              </div>
            </div>
          ))}
          {sending && (
            <p className="sending" role="status">
              NexAssist is replying…
            </p>
          )}
        </div>
        <form className="composer" onSubmit={sendMessage}>
          <label htmlFor="message">Message</label>
          <input
            id="message"
            ref={composer}
            value={message}
            onChange={(event) => setMessage(event.target.value)}
            placeholder="How do I download my account statement?"
            maxLength={500}
            disabled={sending}
          />
          <button type="submit" disabled={sending || !message.trim()}>
            {sending ? "Sending…" : "Send"}
          </button>
        </form>
        {chatError && <p role="alert">{chatError}</p>}
      </section>
    </main>
  );
}

createRoot(document.getElementById("root")).render(
  window.location.pathname === "/evaluation" ? (
    <EvaluationDashboard />
  ) : (
    <App />
  ),
);
