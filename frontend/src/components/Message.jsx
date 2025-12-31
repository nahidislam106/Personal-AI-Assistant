import React from 'react';
import './Message.css';

const Message = ({ message, isUser, sources = [], timestamp }) => {
  return (
    <div className={`message-container ${isUser ? 'user' : 'assistant'}`}>
      <div className="message-bubble">
        <div className="message-content">{message}</div>
        
        {!isUser && sources && sources.length > 0 && (
          <div className="message-sources">
            <span className="sources-label">Sources:</span>
            {sources.map((source, index) => (
              <span key={index} className="source-tag">
                {source}
              </span>
            ))}
          </div>
        )}
        
        {timestamp && (
          <div className="message-timestamp">
            {new Date(timestamp).toLocaleTimeString()}
          </div>
        )}
      </div>
    </div>
  );
};

export default Message;
