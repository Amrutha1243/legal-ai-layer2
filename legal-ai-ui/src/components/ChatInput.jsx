import { useState } from "react";
import api from "../api/api";

export default function ChatInput({ setMessages }) {
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);

  const sendMessage = async () => {
    if (!input.trim() || loading) return;

    const userText = input;

    setMessages(prev => [
      ...prev,
      { sender: "user", text: userText }
    ]);

    setInput("");
    setLoading(true);

    try {
      const res = await api.post("/analyze", {
        user_query: userText,
        user_location: "Hyderabad"
      });

      const data = res.data;

      // 🟢 Display bot understanding
      if (data.understanding?.summary?.what_it_means_for_you) {
        setMessages(prev => [
          ...prev,
          {
            sender: "bot",
            text: data.understanding.summary.what_it_means_for_you
          }
        ]);
      } else {
        setMessages(prev => [
          ...prev,
          {
            sender: "bot",
            text: "I have processed your request."
          }
        ]);
      }

      // 🔒 Ask login if lawyer is required
      if (data.lawyer_recommendation?.required) {
        setMessages(prev => [
          ...prev,
          {
            sender: "bot",
            text: "This requires professional help. Please login to continue.",
            showAuthButtons: true
          }
        ]);
      }

    } catch (err) {
      setMessages(prev => [
        ...prev,
        {
          sender: "bot",
          text: "Sorry, something went wrong. Please try again."
        }
      ]);
    }

    setLoading(false);
  };

  return (
    <div className="p-4 bg-white border-t flex gap-2">
      <input
        type="text"
        value={input}
        disabled={loading}
        onChange={e => setInput(e.target.value)}
        onKeyDown={e => e.key === "Enter" && sendMessage()}
        placeholder="Type your legal question here..."
        className="flex-1 border rounded-lg px-4 py-2 focus:outline-none"
      />
      <button
        onClick={sendMessage}
        disabled={loading}
        className="bg-blue-600 text-white px-4 py-2 rounded-lg disabled:opacity-50"
      >
        {loading ? "..." : "Send"}
      </button>
    </div>
  );
}
