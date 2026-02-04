import { useState } from "react";
import ChatMessage from "../components/ChatMessage";
import ChatInput from "../components/ChatInput";

export default function Chat() {
  const [messages, setMessages] = useState([]);

  const hasUserStarted = messages.some(m => m.sender === "user");

  return (
    <div className="h-screen flex flex-col bg-gray-100">
      {/* Header */}
      <div className="p-4 bg-white shadow text-lg font-semibold">
        Legal AI Assistant
      </div>

      {/* Main Content */}
      <div className="flex-1 overflow-y-auto p-4 flex items-center justify-center">
        {!hasUserStarted ? (
          // 🟢 HERO / WELCOME STATE
          <div className="text-center text-gray-700">
            <h1 className="text-2xl font-medium mb-2">
              Hello 👋
            </h1>
            <p className="text-lg">
              I am your Legal AI Assistant.<br />
              How can I help you today?
            </p>
          </div>
        ) : (
          // 🟢 CHAT MESSAGES
          <div className="w-full space-y-2">
            {messages.map((msg, index) => (
              <ChatMessage
                key={index}
                sender={msg.sender}
                text={msg.text}
                showAuthButtons={msg.showAuthButtons}
              />
            ))}
          </div>
        )}
      </div>

      {/* Input */}
      <ChatInput setMessages={setMessages} />
    </div>
  );
}
