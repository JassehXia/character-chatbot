import React, { useState, useRef, useEffect } from 'react';
import Sidebar from '../components/Sidebar.jsx';
import '../styles/ChattingPage.css';

const ChattingPage = () => {
    const [messages, setMessages] = useState([]);
    const [inputMessage, setInputMessage] = useState('');
    const [selectedCharacter, setSelectedCharacter] = useState('Default AI');
    const messagesEndRef = useRef(null);

    const scrollToBottom = () => {
        messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
    };

    useEffect(() => {
        scrollToBottom();
    }, [messages]);

    const handleSubmit = async (e) => {
        e.preventDefault();
        if (!inputMessage.trim()) return;

        const userMessage = { text: inputMessage, sender: 'user' };
        setMessages(prev => [...prev, userMessage]);
        setInputMessage('');

        try {
            const response = await fetch('http://localhost:8000/api/chat', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    user_email: 'your_test_email@example.com', // <- add this
                    message: inputMessage,
                    character: selectedCharacter,
                }),
            });


            const data = await response.json();
            const botMessage = { text: data.reply, sender: 'bot' };
            setMessages(prev => [...prev, botMessage]);
        } catch (error) {
            console.error('Error:', error);
        }
    };


    const handleCharacterSelect = (character) => {
        setSelectedCharacter(character);
        setMessages([]); // reset chat when switching
    };

    return (
        <div className="chat-page">
            <Sidebar
                selectedCharacter={selectedCharacter}
                onSelectCharacter={handleCharacterSelect}
            />

            <div className="chat-container">
                <div className="chat-header">
                    <h2>{selectedCharacter}</h2>
                </div>

                <div className="messages-container">
                    {messages.map((msg, idx) => (
                        <div key={idx} className={`message ${msg.sender === 'user' ? 'user-message' : 'bot-message'}`}>
                            <p>{msg.text}</p>
                        </div>
                    ))}
                    <div ref={messagesEndRef} />
                </div>

                <form className="input-form" onSubmit={handleSubmit}>
                    <input
                        type="text"
                        value={inputMessage}
                        onChange={(e) => setInputMessage(e.target.value)}
                        placeholder={`Chat with ${selectedCharacter}...`}
                        className="message-input"
                    />
                    <button type="submit" className="send-button">Send</button>
                </form>
            </div>
        </div>
    );
};

export default ChattingPage;
