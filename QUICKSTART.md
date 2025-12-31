# Quick Start Guide

Get your Personal AI Assistant running in 5 minutes! ⚡

## Prerequisites

- Python 3.9 or higher
- Node.js 16 or higher
- 2GB free disk space (for embedding models)

## Installation

### Option 1: Automated Setup (Recommended)

```bash
# Run the complete setup script
./setup.sh
```

This will:
- Set up the backend Python environment
- Install all backend dependencies
- Set up the frontend Node environment
- Install all frontend dependencies
- Create configuration files

### Option 2: Manual Setup

#### Backend Setup
```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
```

#### Frontend Setup
```bash
cd frontend
npm install
cp .env.example .env
```

## Running the Application

### 1. Start the Backend

```bash
cd backend
source venv/bin/activate  # On Windows: venv\Scripts\activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at:
- API: http://localhost:8000
- Docs: http://localhost:8000/docs

### 2. Add Sample Data (Optional but Recommended)

In a new terminal:

```bash
cd backend
source venv/bin/activate
python populate_data.py
```

This adds sample profile, education, projects, skills, and notes.

### 3. Start the Frontend

In another terminal:

```bash
cd frontend
npm run dev
```

Frontend will be available at: http://localhost:5173

## First Use

1. Open http://localhost:5173 in your browser
2. You'll see the chat interface with suggested questions
3. Try asking:
   - "Tell me about yourself"
   - "What are your skills?"
   - "What projects have you worked on?"
   - "What's your education background?"

## Adding Your Own Data

You can add your personal data through the API:

### Using the API Docs (Easiest)

1. Go to http://localhost:8000/docs
2. Click on any endpoint (e.g., "POST /api/profile")
3. Click "Try it out"
4. Edit the JSON with your data
5. Click "Execute"

### Using curl

```bash
# Create your profile
curl -X POST http://localhost:8000/api/profile \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Your Name",
    "email": "your.email@example.com",
    "bio": "Your bio here",
    "location": "Your location",
    "github": "https://github.com/yourusername"
  }'

# Add a project
curl -X POST http://localhost:8000/api/projects \
  -H "Content-Type: application/json" \
  -d '{
    "name": "My Awesome Project",
    "description": "Description of your project",
    "technologies": ["Python", "React", "Docker"],
    "github_url": "https://github.com/yourusername/project"
  }'
```

## Troubleshooting

### Backend won't start
- Check Python version: `python3 --version` (should be 3.9+)
- Make sure virtual environment is activated
- Try reinstalling dependencies: `pip install -r requirements.txt`

### Frontend won't start
- Check Node version: `node --version` (should be 16+)
- Clear and reinstall: `rm -rf node_modules && npm install`

### Chat doesn't respond
- Ensure backend is running at http://localhost:8000
- Check browser console for errors
- Verify CORS settings in backend/.env

### "No documents found" message
- Add some data using the API or populate_data.py script
- Rebuild the index: `curl -X POST http://localhost:8000/api/rebuild-index`

## Next Steps

- Read [DEVELOPMENT.md](DEVELOPMENT.md) for development guide
- Check [README.md](README.md) for full documentation
- Customize the assistant's responses in `backend/app/services/retrieval.py`
- Modify the UI styling in `frontend/src/components/*.css`

## Need Help?

Common issues and solutions:

1. **Port already in use**: Change ports in .env files
2. **CORS errors**: Update CORS_ORIGINS in backend/.env
3. **Database locked**: Close other instances of the backend
4. **Model download slow**: First run downloads ~100MB embedding model

Enjoy your Personal AI Assistant! 🎉
