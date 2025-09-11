#!/bin/bash

# Docent AI Development Startup Script

echo "🎨 Starting Docent AI Development Environment..."

# Check if .env exists
if [ ! -f "packages/backend/.env" ]; then
    echo "⚠️  Warning: packages/backend/.env not found"
    echo "   Please copy packages/backend/.env.sample to packages/backend/.env"
    echo "   and add your OpenAI API key"
    echo ""
    echo "📝 To create .env file:"
    echo "   cp packages/backend/.env.sample packages/backend/.env"
    echo "   # Then edit packages/backend/.env with your OpenAI API key"
    echo ""
    read -p "Press Enter to continue or Ctrl+C to exit..."
fi

# Function to check if port is in use
check_port() {
    if lsof -Pi :$1 -sTCP:LISTEN -t >/dev/null ; then
        echo "⚠️  Port $1 is already in use"
        return 1
    fi
    return 0
}

# Check ports
echo "🔍 Checking ports..."
check_port 3000 || echo "   Frontend may not start on port 3000"
check_port 8000 || echo "   Backend may not start on port 8000"

echo ""
echo "🚀 Starting services..."
echo "   Frontend: http://localhost:3000"
echo "   Backend:  http://localhost:8000"
echo "   API Docs: http://localhost:8000/docs"
echo ""

# Start backend in background
echo "📡 Starting backend..."
cd packages/backend
if [ -d "venv" ]; then
    source venv/bin/activate
else
    echo "⚠️  Virtual environment not found. Creating one..."
    python -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
fi

python -m uvicorn server:api --reload --port 8000 &
BACKEND_PID=$!
cd ../..

# Wait a moment for backend to start
sleep 2

# Start frontend
echo "🎨 Starting frontend..."
cd packages/frontend
npm start &
FRONTEND_PID=$!
cd ../..

echo ""
echo "✅ Development environment started!"
echo "   Backend PID: $BACKEND_PID"
echo "   Frontend PID: $FRONTEND_PID"
echo ""
echo "Press Ctrl+C to stop all services"

# Function to cleanup on exit
cleanup() {
    echo ""
    echo "🛑 Stopping services..."
    kill $BACKEND_PID 2>/dev/null
    kill $FRONTEND_PID 2>/dev/null
    echo "✅ Services stopped"
    exit 0
}

# Set trap to cleanup on script exit
trap cleanup SIGINT SIGTERM

# Wait for processes
wait
