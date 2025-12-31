# System Architecture

## Overview Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                         USER BROWSER                         │
│                                                               │
│  ┌───────────────────────────────────────────────────────┐  │
│  │              React Frontend (Port 5173)               │  │
│  │                                                       │  │
│  │  ├─ Chat.jsx (Main Interface)                        │  │
│  │  ├─ Message.jsx (Chat Bubbles)                       │  │
│  │  ├─ LoadingDots.jsx (Animation)                      │  │
│  │  └─ api.js (HTTP Client)                             │  │
│  └───────────────────────────────────────────────────────┘  │
└────────────────────────┬──────────────────────────────────────┘
                         │ HTTP/REST API
                         │ (Axios)
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                   FastAPI Backend (Port 8000)                │
│                                                               │
│  ┌──────────────────────────────────────────────────────┐   │
│  │                    main.py                            │   │
│  │  ├─ CORS Middleware                                   │   │
│  │  ├─ Rate Limiting                                     │   │
│  │  ├─ Request Logging                                   │   │
│  │  └─ Error Handling                                    │   │
│  └──────────────────────────────────────────────────────┘   │
│                         │                                     │
│         ┌───────────────┴───────────────┐                    │
│         ▼                               ▼                    │
│  ┌─────────────┐              ┌──────────────────┐          │
│  │   Data API  │              │    Chat API      │          │
│  │  routes.py  │              │    chat.py       │          │
│  │             │              │                  │          │
│  │ GET /profile│              │ POST /chat       │          │
│  │ POST /edu   │              │                  │          │
│  │ POST /proj  │              └────────┬─────────┘          │
│  │ POST /skill │                       │                    │
│  │ POST /notes │                       │                    │
│  └──────┬──────┘                       │                    │
│         │                              │                    │
│         ▼                              ▼                    │
│  ┌─────────────────────────────────────────────────────┐   │
│  │              CRUD Operations (crud.py)               │   │
│  │  ├─ Create/Read/Update/Delete                        │   │
│  │  ├─ get_all_data_for_embeddings()                    │   │
│  │  └─ save_chat_history()                              │   │
│  └────────┬─────────────────────────────┬────────────────┘   │
│           │                             │                    │
│           ▼                             ▼                    │
│  ┌──────────────────┐       ┌────────────────────────────┐  │
│  │  SQLAlchemy ORM  │       │    Retrieval Service       │  │
│  │   (models.py)    │       │    (retrieval.py)          │  │
│  │                  │       │                            │  │
│  │  ├─ Profile      │       │  ├─ retrieve_context()     │  │
│  │  ├─ Education    │       │  ├─ generate_response()    │  │
│  │  ├─ Project      │       │  └─ update_index()         │  │
│  │  ├─ Skill        │       └──────────┬─────────────────┘  │
│  │  ├─ Note         │                  │                    │
│  │  └─ ChatHistory  │                  ▼                    │
│  └────────┬─────────┘       ┌────────────────────────────┐  │
│           │                 │   Embedding Service        │  │
│           │                 │   (embeddings.py)          │  │
│           │                 │                            │  │
│           │                 │  ├─ SentenceTransformer    │  │
│           │                 │  ├─ FAISS Index            │  │
│           │                 │  ├─ create_embeddings()    │  │
│           │                 │  ├─ build_index()          │  │
│           │                 │  └─ search()               │  │
│           │                 └──────────┬─────────────────┘  │
│           ▼                            ▼                    │
│  ┌──────────────────┐       ┌────────────────────────────┐  │
│  │  SQLite Database │       │  FAISS Vector Index        │  │
│  │                  │       │                            │  │
│  │  personal_       │       │  embeddings/               │  │
│  │  assistant.db    │       │  ├─ faiss.index            │  │
│  │                  │       │  └─ documents.pkl          │  │
│  └──────────────────┘       └────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

## Data Flow

### 1. Adding Personal Data

```
User Input → Frontend → POST /api/{endpoint}
                          ↓
                     CRUD Operation
                          ↓
                    Save to Database
                          ↓
              Get all data for embeddings
                          ↓
            Create text embeddings (vectors)
                          ↓
           Build/Update FAISS index
                          ↓
            Save index to disk
```

### 2. Chat Query Processing

```
User Message → Frontend → POST /api/chat
                            ↓
                  Create query embedding
                            ↓
                Search FAISS index (cosine similarity)
                            ↓
            Retrieve top-k similar documents
                            ↓
              Extract sources and contexts
                            ↓
          Generate response based on:
          - Query intent
          - Retrieved contexts
          - Rule-based logic
                            ↓
                Save to chat history
                            ↓
        Return response with sources
                            ↓
              Display in frontend
```

## Component Interactions

### Backend Components

```
┌─────────────────────────────────────────────────┐
│              FastAPI Application                 │
│                                                  │
│  ┌──────────────┐        ┌──────────────┐      │
│  │   Config     │───────▶│  Database    │      │
│  │  settings    │        │  connection  │      │
│  └──────────────┘        └──────────────┘      │
│         │                        │              │
│         ▼                        ▼              │
│  ┌──────────────────────────────────────────┐  │
│  │          API Routes Layer                 │  │
│  │  ┌────────────┐    ┌─────────────────┐   │  │
│  │  │ Data CRUD  │    │   Chat API      │   │  │
│  │  └─────┬──────┘    └────────┬────────┘   │  │
│  └────────┼────────────────────┼────────────┘  │
│           │                    │                │
│           ▼                    ▼                │
│  ┌──────────────┐    ┌─────────────────────┐  │
│  │ CRUD Service │    │ Retrieval Service   │  │
│  └──────┬───────┘    └──────────┬──────────┘  │
│         │                       │              │
│         ▼                       ▼              │
│  ┌──────────────┐    ┌─────────────────────┐  │
│  │    Models    │    │ Embedding Service   │  │
│  └──────────────┘    └─────────────────────┘  │
└─────────────────────────────────────────────────┘
```

### Frontend Components

```
┌─────────────────────────────────────────┐
│          React Application               │
│                                          │
│  ┌────────────────────────────────────┐ │
│  │          App.jsx                   │ │
│  │  (Root Component)                  │ │
│  └───────────────┬────────────────────┘ │
│                  │                       │
│                  ▼                       │
│  ┌────────────────────────────────────┐ │
│  │          Chat.jsx                  │ │
│  │  ┌──────────────────────────────┐ │ │
│  │  │ State Management (useState)  │ │ │
│  │  │ - messages[]                 │ │ │
│  │  │ - inputValue                 │ │ │
│  │  │ - isLoading                  │ │ │
│  │  │ - error                      │ │ │
│  │  └──────────────────────────────┘ │ │
│  │                                   │ │
│  │  ┌──────────────────────────────┐ │ │
│  │  │ Message Components           │ │ │
│  │  │  (Message.jsx × N)           │ │ │
│  │  └──────────────────────────────┘ │ │
│  │                                   │ │
│  │  ┌──────────────────────────────┐ │ │
│  │  │ LoadingDots                  │ │ │
│  │  │  (conditional)               │ │ │
│  │  └──────────────────────────────┘ │ │
│  │                                   │ │
│  │  ┌──────────────────────────────┐ │ │
│  │  │ Input & Send Button          │ │ │
│  │  └──────────────────────────────┘ │ │
│  └────────────┬───────────────────────┘ │
│               │                         │
│               ▼                         │
│  ┌────────────────────────────────────┐ │
│  │      API Service (api.js)          │ │
│  │  ├─ sendChatMessage()              │ │
│  │  ├─ getProfile()                   │ │
│  │  └─ create/get/delete methods     │ │
│  └────────────────────────────────────┘ │
└─────────────────────────────────────────┘
```

## Technology Stack Details

### Backend Stack
- **FastAPI**: Modern, fast web framework for building APIs
- **SQLAlchemy**: SQL toolkit and ORM
- **Pydantic**: Data validation using Python type annotations
- **Sentence Transformers**: Generate text embeddings
- **FAISS**: Efficient similarity search and clustering
- **SlowAPI**: Rate limiting middleware
- **Uvicorn**: ASGI server

### Frontend Stack
- **React 18**: UI library with hooks
- **Vite**: Fast build tool and dev server
- **Axios**: HTTP client for API requests
- **CSS3**: Modern styling with animations

### Database & Storage
- **SQLite**: Embedded relational database (structured data)
- **FAISS**: Vector database (embeddings)
- **File System**: Persistent storage for index and embeddings

## Security Layers

```
User Request
     │
     ▼
┌─────────────────────────────┐
│    CORS Middleware          │  ← Origin validation
└──────────┬──────────────────┘
           ▼
┌─────────────────────────────┐
│    Rate Limiter             │  ← Request throttling
└──────────┬──────────────────┘
           ▼
┌─────────────────────────────┐
│    Input Validation         │  ← Pydantic schemas
└──────────┬──────────────────┘
           ▼
┌─────────────────────────────┐
│    SQLAlchemy ORM           │  ← SQL injection protection
└──────────┬──────────────────┘
           ▼
┌─────────────────────────────┐
│    Business Logic           │
└─────────────────────────────┘
```

## Scalability Considerations

### Current Architecture (Single User)
- SQLite database
- Local FAISS index
- In-memory caching
- Single server instance

### Future Enhancements for Multi-User

```
┌──────────────────────────────────────────────┐
│           Load Balancer                       │
└────────────┬─────────────────────────────────┘
             │
     ┌───────┴────────┐
     ▼                ▼
┌─────────┐      ┌─────────┐
│ API     │      │ API     │  ← Multiple instances
│ Server 1│      │ Server 2│
└────┬────┘      └────┬────┘
     │                │
     └────────┬───────┘
              ▼
┌─────────────────────────────┐
│   PostgreSQL Database        │  ← Shared database
└─────────────────────────────┘
              │
              ▼
┌─────────────────────────────┐
│   Redis Cache                │  ← Session management
└─────────────────────────────┘
              │
              ▼
┌─────────────────────────────┐
│   Pinecone/Weaviate          │  ← Managed vector DB
└─────────────────────────────┘
```

## Deployment Architecture

### Development
```
localhost:8000  (Backend)
localhost:5173  (Frontend)
```

### Production
```
┌────────────────────────────────────────┐
│         CDN (Frontend Assets)          │
└──────────────┬─────────────────────────┘
               │
               ▼
┌────────────────────────────────────────┐
│      Reverse Proxy (Nginx/Caddy)       │
│      - HTTPS termination                │
│      - Static file serving              │
└──────────────┬─────────────────────────┘
               │
               ▼
┌────────────────────────────────────────┐
│      FastAPI (Gunicorn + Uvicorn)      │
│      - Multiple workers                 │
│      - Process management              │
└──────────────┬─────────────────────────┘
               │
       ┌───────┴────────┐
       ▼                ▼
┌─────────────┐  ┌──────────────┐
│ PostgreSQL  │  │ S3/Object    │
│ Database    │  │ Storage      │
└─────────────┘  └──────────────┘
```
