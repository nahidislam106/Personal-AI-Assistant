#!/bin/bash

# Personal AI Assistant - Frontend Setup Script

echo "🚀 Setting up Personal AI Assistant Frontend..."

# Check Node.js version
node_version=$(node --version 2>&1)
echo "✓ Node.js version: $node_version"

# Install dependencies
echo "📥 Installing dependencies..."
npm install

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "📝 Creating .env file..."
    cp .env.example .env
    echo "✓ Created .env file"
else
    echo "✓ .env file already exists"
fi

echo ""
echo "✅ Frontend setup complete!"
echo ""
echo "To start the development server:"
echo "npm run dev"
echo ""
echo "Frontend will be available at: http://localhost:5173"
echo ""
