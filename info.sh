#!/bin/bash

# Personal AI Assistant - Project Information Display

echo "╔══════════════════════════════════════════════════════════════╗"
echo "║         🤖 Personal AI Assistant - Project Overview          ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo ""

# Check if we're in the right directory
if [ ! -f "README.md" ]; then
    echo "❌ Please run this script from the AI project root directory"
    exit 1
fi

echo "📊 PROJECT STATISTICS"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Count files
backend_files=$(find backend/app -name "*.py" 2>/dev/null | wc -l)
frontend_files=$(find frontend/src -name "*.jsx" -o -name "*.js" -o -name "*.css" 2>/dev/null | wc -l)
doc_files=$(ls *.md 2>/dev/null | wc -l)

echo "Backend Python files:    $backend_files"
echo "Frontend JS/CSS files:   $frontend_files"
echo "Documentation files:     $doc_files"
echo ""

# Count lines of code
if command -v cloc &> /dev/null; then
    echo "Lines of Code:"
    cloc backend/app frontend/src --quiet 2>/dev/null | tail -5
else
    python_lines=$(find backend/app -name "*.py" -exec wc -l {} + 2>/dev/null | tail -1 | awk '{print $1}')
    js_lines=$(find frontend/src \( -name "*.jsx" -o -name "*.js" \) -exec wc -l {} + 2>/dev/null | tail -1 | awk '{print $1}')
    echo "Python (backend):        ~$python_lines lines"
    echo "JavaScript (frontend):   ~$js_lines lines"
fi
echo ""

echo "📦 DEPENDENCIES"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
backend_deps=$(grep -c "^[a-zA-Z]" backend/requirements.txt 2>/dev/null || echo "0")
frontend_deps=$(grep -c "\".*\":.*" frontend/package.json 2>/dev/null || echo "0")
echo "Backend dependencies:    $backend_deps packages"
echo "Frontend dependencies:   ~$frontend_deps packages"
echo ""

echo "🎯 FEATURES IMPLEMENTED"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "✅ Conversational AI chat interface"
echo "✅ Vector-based RAG system (FAISS)"
echo "✅ Personal data management (5 data types)"
echo "✅ REST API with 15+ endpoints"
echo "✅ React frontend with modern UI"
echo "✅ Rate limiting & security"
echo "✅ Comprehensive documentation"
echo "✅ Setup & test automation"
echo ""

echo "🔧 TECHNOLOGY STACK"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "Backend:   FastAPI, SQLAlchemy, FAISS, Sentence Transformers"
echo "Frontend:  React 18, Vite, Axios"
echo "Database:  SQLite (vector: FAISS)"
echo "AI/ML:     all-MiniLM-L6-v2 embeddings"
echo ""

echo "📁 PROJECT STRUCTURE"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
tree -L 2 -I 'node_modules|venv|__pycache__|*.pyc|embeddings' 2>/dev/null || {
    echo "backend/"
    echo "  ├── app/          (FastAPI application)"
    echo "  │   ├── api/      (API endpoints)"
    echo "  │   └── services/ (AI/embeddings)"
    echo "  └── requirements.txt"
    echo ""
    echo "frontend/"
    echo "  ├── src/"
    echo "  │   ├── components/ (React UI)"
    echo "  │   └── services/   (API client)"
    echo "  └── package.json"
}
echo ""

echo "📚 DOCUMENTATION"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
ls -1 *.md 2>/dev/null | while read file; do
    lines=$(wc -l < "$file" 2>/dev/null)
    printf "%-25s %5d lines\n" "$file" "$lines"
done
echo ""

echo "🚀 QUICK START COMMANDS"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "Setup:     ./setup.sh"
echo "Backend:   cd backend && source venv/bin/activate && uvicorn app.main:app --reload"
echo "Data:      cd backend && source venv/bin/activate && python populate_data.py"
echo "Frontend:  cd frontend && npm run dev"
echo "Test:      ./test.sh"
echo ""

echo "🌐 URLs"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "Frontend:  http://localhost:5173"
echo "Backend:   http://localhost:8000"
echo "API Docs:  http://localhost:8000/docs"
echo ""

echo "📖 READ THESE FIRST"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "1. QUICKSTART.md     - Get running in 5 minutes"
echo "2. README.md         - Complete documentation"
echo "3. DEVELOPMENT.md    - Development guide"
echo "4. ARCHITECTURE.md   - System design"
echo ""

echo "✨ PROJECT HIGHLIGHTS"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🎯 Portfolio-ready full-stack AI application"
echo "🚀 Modern tech stack with React + FastAPI"
echo "🤖 Real AI/ML with vector search (RAG)"
echo "📦 Complete with docs, tests, and automation"
echo "🔒 Security best practices included"
echo "📈 Extensible architecture"
echo ""

echo "╔══════════════════════════════════════════════════════════════╗"
echo "║              Ready to build your AI assistant!               ║"
echo "║                Run: ./setup.sh to begin                      ║"
echo "╚══════════════════════════════════════════════════════════════╝"
