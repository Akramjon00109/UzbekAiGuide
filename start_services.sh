#!/bin/bash

# Start FastAPI backend in background
echo "🚀 Starting FastAPI backend on port 8000..."
cd api && python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload &
BACKEND_PID=$!

# Wait for backend to start
sleep 3

# Start React frontend on port 5000
echo "🌐 Starting React frontend on port 5000..."
cd web && npm run dev

# If frontend stops, kill backend too
kill $BACKEND_PID