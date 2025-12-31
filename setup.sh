#!/bin/bash

# Personal AI Assistant - Complete Setup Script

echo "🤖 Personal AI Assistant - Complete Setup"
echo "=========================================="
echo ""

# Check if backend directory exists
if [ ! -d "backend" ]; then
    echo "❌ Error: backend directory not found"
    echo "Please run this script from the AI project root directory"
    exit 1
fi

# Check if frontend directory exists
if [ ! -d "frontend" ]; then
    echo "❌ Error: frontend directory not found"
    echo "Please run this script from the AI project root directory"
    exit 1
fi

# Setup backend
echo "🔧 Setting up backend..."
cd backend
chmod +x setup.sh
./setup.sh
cd ..
echo ""

# Setup frontend
echo "🔧 Setting up frontend..."
cd frontend
chmod +x setup.sh
./setup.sh
cd ..
echo ""

echo "✅ Complete setup finished!"
echo ""
echo "📋 Next steps:"
echo ""
echo "1. Start the backend:"
echo "   cd backend"
echo "   source venv/bin/activate"
echo "   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"
echo ""
echo "2. In a new terminal, populate sample data:"
echo "   cd backend"
echo "   source venv/bin/activate"
echo "   python populate_data.py"
echo ""
echo "3. In another terminal, start the frontend:"
echo "   cd frontend"
echo "   npm run dev"
echo ""
echo "4. Open http://localhost:5173 in your browser"
echo ""
echo "📚 For more information, see README.md"
echo ""
