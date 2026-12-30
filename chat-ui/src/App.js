import React, { useState, useRef, useEffect } from 'react';
import './App.css';
import ChatMessage from './components/ChatMessage';
import ChatInput from './components/ChatInput';
import axios from 'axios';

const STORAGE_KEY = 'qwen-chats';

const newChat = () => ({
  id: Date.now(),
  messages: [
    {
      id: 1,
      sender: 'assistant',
      text: 'Hello! I\'m your AI assistant. How can I help you today?',
      timestamp: new Date()
    }
  ]
});

// Conversations are kept in this browser only.
const loadChats = () => {
  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY));
    if (Array.isArray(saved) && saved.length > 0) {
      return saved.map(chat => ({
        ...chat,
        messages: chat.messages.map(m => ({ ...m, timestamp: new Date(m.timestamp) }))
      }));
    }
  } catch (error) {
    console.error('Could not read the saved chats:', error);
  }
  return [newChat()];
};

const titleOf = (chat) => chat.messages.find(m => m.sender === 'user')?.text || 'New chat';

function App() {
  const [chats, setChats] = useState(loadChats);
  const [activeId, setActiveId] = useState(() => chats[0].id);
  const messages = chats.find(chat => chat.id === activeId).messages;
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(scrollToBottom, [messages]);

  useEffect(() => {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(chats));
    } catch (error) {
      console.error('Could not save the chats:', error);
    }
  }, [chats]);

  const handleSendMessage = async (message) => {
    if (!message.trim()) return;
    // The answer belongs to this chat, even if another one is opened meanwhile.
    const addMessage = (added) => setChats(prev => prev.map(chat =>
      chat.id === activeId ? { ...chat, messages: [...chat.messages, added] } : chat));

    // Add user message
    const userMessage = {
      id: Date.now(),
      sender: 'user',
      text: message,
      timestamp: new Date()
    };

    addMessage(userMessage);
    setIsLoading(true);

    try {
      // Call your backend API here
      const response = await axios.post('http://localhost:8080/chat', {
        message: message,
        history: messages.slice(1).filter(m => !m.isError).map(m => ({ role: m.sender, content: m.text }))
      });

      // Add assistant response
      const assistantMessage = {
        id: Date.now() + 1,
        sender: 'assistant',
        text: response.data.reply || 'Sorry, I couldn\'t process your request.',
        timestamp: new Date()
      };

      addMessage(assistantMessage);
    } catch (error) {
      console.error('Error sending message:', error);
      
      // Add error message
      const errorMessage = {
        id: Date.now() + 1,
        sender: 'assistant',
        text: 'Sorry, I\'m having trouble connecting to the server. Please try again.',
        isError: true,
        timestamp: new Date()
      };

      addMessage(errorMessage);
    } finally {
      setIsLoading(false);
    }
  };

  const handleNewChat = () => {
    const unused = chats.find(chat => titleOf(chat) === 'New chat');
    const chat = unused || newChat();
    if (!unused) setChats(prev => [chat, ...prev]);
    setActiveId(chat.id);
  };

  const handleDeleteChat = (chat) => {
    if (!window.confirm(`Delete "${titleOf(chat)}"?`)) return;
    const rest = chats.filter(c => c.id !== chat.id);
    const remaining = rest.length > 0 ? rest : [newChat()];
    setChats(remaining);
    if (chat.id === activeId) setActiveId(remaining[0].id);
  };

  return (
    <div className="app">
      {/* Sidebar */}
      <div className="sidebar">
        <div className="sidebar-header">
          <button className="new-chat-btn" onClick={handleNewChat} disabled={isLoading}>
            + New chat
          </button>
        </div>
        <div className="sidebar-content">
          <div className="chat-history">
            {chats.map((chat) => (
              <div key={chat.id} className={`chat-item ${chat.id === activeId ? 'active' : ''}`}>
                <button className="chat-title" onClick={() => setActiveId(chat.id)} disabled={isLoading}>
                  {titleOf(chat)}
                </button>
                <button
                  className="chat-delete"
                  onClick={() => handleDeleteChat(chat)}
                  disabled={isLoading}
                  aria-label={`Delete ${titleOf(chat)}`}
                >
                  ×
                </button>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Main Chat Area */}
      <div className="main-content">
        <div className="chat-container">
          <div className="messages-container">
            {messages.map((message) => (
              <ChatMessage key={message.id} message={message} />
            ))}
            {isLoading && (
              <div className="message assistant">
                <div className="avatar">🤖</div>
                <div className="message-content">
                  <div className="typing-indicator">
                    <span></span>
                    <span></span>
                    <span></span>
                  </div>
                </div>
              </div>
            )}
            <div ref={messagesEndRef} />
          </div>
          <ChatInput onSendMessage={handleSendMessage} isLoading={isLoading} />
        </div>
      </div>
    </div>
  );
}

export default App;
