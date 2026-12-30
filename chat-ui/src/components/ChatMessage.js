import React from 'react';

const ChatMessage = ({ message }) => {
  // Add safety check for message prop
  if (!message) {
    return null;
  }

  const { sender, text, timestamp } = message;

  return (
    <div className={`message ${sender}`}>
      <div className="avatar">
        {sender === 'user' ? '👤' : '🤖'}
      </div>
      <div className="message-content">
        <div className="message-text" dir="auto">
          {text}
        </div>
        <div className="message-timestamp">
          {timestamp.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
        </div>
      </div>
    </div>
  );
};

export default ChatMessage;
