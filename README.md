# Personal AI Assistant 🤖

A conversational AI assistant that answers questions using your personal data. Built with React, FastAPI, and vector-based search for intelligent data retrieval.

## 🌟 Features

- **Conversational Chat Interface**: Modern, responsive chat UI
- **Personal Data Management**: Store and manage profile, education, projects, skills, and notes
- **Intelligent Search**: Vector-based RAG (Retrieval-Augmented Generation) using FAISS
- **CRUD APIs**: Full REST API for managing personal data
- **Extendable Architecture**: Easy to add new data sources and capabilities
- **Security**: Rate limiting, CORS, input validation, and logging

## 🏗️ Tech Stack

### Frontend
- React.js with Hooks
- Axios for API calls
- Modern chat UI with auto-scroll
- Loading states and error handling

### Backend
- FastAPI (Python)
- SQLite database
- FAISS for vector embeddings
- Sentence Transformers for text embeddings

### AI/Logic
- Vector-based semantic search
- RAG-style retrieval
- Contextual response generation
- Rule-based fallback responses

## 📁 Project Structure

```
AI/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI application
│   │   ├── config.py            # Configuration
│   │   ├── database.py          # Database setup
│   │   ├── models.py            # SQLAlchemy models
│   │   ├── schemas.py           # Pydantic schemas
│   │   ├── crud.py              # CRUD operations
│   │   ├── api/
│   │   │   ├── routes.py        # API endpoints
│   │   │   └── chat.py          # Chat endpoint
│   │   └── services/
│   │       ├── embeddings.py    # Vector embeddings
│   │       └── retrieval.py     # RAG logic
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Chat.jsx         # Main chat component
│   │   │   ├── Message.jsx      # Message bubble
│   │   │   └── LoadingDots.jsx  # Loading animation
│   │   ├── services/
│   │   │   └── api.js           # API service
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   └── .env.example
└── README.md
```

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Node.js 16+
- npm or yarn

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Run the server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The backend will be available at `http://localhost:8000`
API docs at `http://localhost:8000/docs`

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Create .env file
cp .env.example .env

# Run the development server
npm run dev
```

The frontend will be available at `http://localhost:5173`

## 📚 API Endpoints

### Personal Data Management

- `POST /api/profile` - Create/update profile
- `GET /api/profile` - Get profile
- `POST /api/education` - Add education
- `GET /api/education` - List education
- `POST /api/projects` - Add project
- `GET /api/projects` - List projects
- `POST /api/skills` - Add skills
- `GET /api/skills` - List skills
- `POST /api/notes` - Add note
- `GET /api/notes` - List notes

### AI Chat

- `POST /api/chat` - Send message and get AI response

Request:
```json
{
  "message": "Tell me about your education"
}
```

Response:
```json
{
  "reply": "Based on my education background...",
  "sources": ["education", "profile"],
  "context_used": ["Bachelor's degree in Computer Science..."]
}
```

## 🔧 Configuration

### Backend (.env)
```env
DATABASE_URL=sqlite:///./personal_assistant.db
CORS_ORIGINS=http://localhost:5173,http://localhost:3000
RATE_LIMIT_PER_MINUTE=60
LOG_LEVEL=INFO
```

### Frontend (.env)
```env
VITE_API_URL=http://localhost:8000
```

## 🎯 Usage Examples

1. **Add Personal Data**:
   ```bash
   curl -X POST http://localhost:8000/api/profile \
     -H "Content-Type: application/json" \
     -d '{"name": "John Doe", "bio": "Software Engineer with 5 years experience"}'
   ```

2. **Chat with Assistant**:
   ```bash
   curl -X POST http://localhost:8000/api/chat \
     -H "Content-Type: application/json" \
     -d '{"message": "What are my skills?"}'
   ```

## 🛠️ Development

### Adding New Data Sources

1. Create a new model in `backend/app/models.py`
2. Add corresponding schema in `backend/app/schemas.py`
3. Create CRUD operations in `backend/app/crud.py`
4. Add API routes in `backend/app/api/routes.py`
5. Update embeddings service to include new data

### Extending AI Capabilities

- Modify `backend/app/services/retrieval.py` for custom retrieval logic
- Update `backend/app/api/chat.py` for response generation
- Add new embedding models in `backend/app/services/embeddings.py`

## 🔒 Security Features

- CORS protection
- Rate limiting (60 requests/minute)
- Input validation with Pydantic
- SQL injection protection via SQLAlchemy ORM
- Request logging
- Environment-based configuration

## 📈 Future Enhancements

- [ ] Multi-user support with authentication
- [ ] File upload (PDF, DOCX, TXT)
- [ ] Integration with external APIs (GitHub, LinkedIn)
- [ ] Conversation memory and context
- [ ] Export chat history
- [ ] Voice input/output
- [ ] Mobile-responsive design improvements

## 📝 License

MIT License - feel free to use this project for your portfolio or personal use.

## 🤝 Contributing

This is a portfolio project, but suggestions and improvements are welcome!

## 📧 Contact

Built with ❤️ for showcasing AI and full-stack development skills.
