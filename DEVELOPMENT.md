# Personal AI Assistant - Development Guide

## Development Workflow

### Backend Development

```bash
cd backend
source venv/bin/activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The backend runs with hot-reload enabled, so changes to Python files will automatically restart the server.

### Frontend Development

```bash
cd frontend
npm run dev
```

The frontend runs with Vite's hot module replacement (HMR), so changes are reflected immediately.

## Testing the API

### Using curl

```bash
# Get profile
curl http://localhost:8000/api/profile

# Create profile
curl -X POST http://localhost:8000/api/profile \
  -H "Content-Type: application/json" \
  -d '{"name": "Test User", "bio": "Software Developer"}'

# Send chat message
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What are your skills?"}'
```

### Using the API Docs

FastAPI provides automatic interactive API documentation:

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Adding New Data Sources

1. **Create a new model** in `backend/app/models.py`:
```python
class NewDataType(Base):
    __tablename__ = "new_data"
    id = Column(Integer, primary_key=True, index=True)
    # Add your fields here
```

2. **Create schemas** in `backend/app/schemas.py`:
```python
class NewDataBase(BaseModel):
    # Define fields
    pass

class NewDataCreate(NewDataBase):
    pass

class NewDataResponse(NewDataBase):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True
```

3. **Add CRUD operations** in `backend/app/crud.py`:
```python
def get_new_data(db: Session):
    return db.query(models.NewDataType).all()

def create_new_data(db: Session, data: schemas.NewDataCreate):
    db_data = models.NewDataType(**data.model_dump())
    db.add(db_data)
    db.commit()
    db.refresh(db_data)
    return db_data
```

4. **Add API routes** in `backend/app/api/routes.py`:
```python
@router.post("/new-data", response_model=schemas.NewDataResponse)
def create_new_data_endpoint(data: schemas.NewDataCreate, db: Session = Depends(get_db)):
    return crud.create_new_data(db, data)
```

5. **Update embeddings** in `backend/app/crud.py`:
Add your new data type to `get_all_data_for_embeddings()` function.

## Customizing the AI Responses

Edit `backend/app/services/retrieval.py` to customize how the assistant generates responses:

- Modify `generate_response()` to change response logic
- Add new response builders for specific topics
- Adjust the number of contexts retrieved
- Change the fallback response behavior

## Styling the Frontend

All styles are in CSS files:
- `frontend/src/components/Chat.css` - Main chat interface
- `frontend/src/components/Message.css` - Message bubbles
- `frontend/src/App.css` - Global app styles

## Environment Variables

### Backend (.env)
```env
DATABASE_URL=sqlite:///./personal_assistant.db
CORS_ORIGINS=http://localhost:5173,http://localhost:3000
RATE_LIMIT_PER_MINUTE=60
LOG_LEVEL=INFO
EMBEDDING_MODEL=all-MiniLM-L6-v2
```

### Frontend (.env)
```env
VITE_API_URL=http://localhost:8000
```

## Common Issues

### Backend won't start
- Ensure virtual environment is activated
- Check Python version (3.9+)
- Verify all dependencies are installed: `pip install -r requirements.txt`

### Frontend won't start
- Ensure Node.js is installed (16+)
- Clear node_modules and reinstall: `rm -rf node_modules && npm install`

### CORS errors
- Check that backend CORS_ORIGINS includes your frontend URL
- Verify frontend is using correct API_URL

### Embeddings not working
- First run may take time to download the embedding model
- Check `embeddings/` directory is writable
- Verify FAISS is installed correctly

## Production Deployment

### Backend

1. Set production environment variables
2. Use a production WSGI server:
```bash
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker
```

3. Use PostgreSQL instead of SQLite:
```env
DATABASE_URL=postgresql://user:pass@localhost/dbname
```

### Frontend

1. Build for production:
```bash
npm run build
```

2. Serve the `dist/` folder with a web server (Nginx, Caddy, etc.)

## Database Migrations

For production use, consider using Alembic for database migrations:

```bash
pip install alembic
alembic init migrations
```

## Security Considerations

- Add authentication/authorization for multi-user support
- Use HTTPS in production
- Set strong CORS policies
- Implement proper input sanitization
- Use environment variables for secrets
- Add rate limiting per user/API key

## Performance Optimization

- Use connection pooling for database
- Cache frequently accessed data
- Optimize embedding batch sizes
- Consider using a faster vector DB (Pinecone, Weaviate) for large datasets
- Implement pagination for list endpoints

## Contributing

This is a portfolio project, but improvements are welcome! Areas for contribution:

- Additional data sources
- Better AI response generation
- UI/UX improvements
- Test coverage
- Documentation
- Docker support
- Authentication system
