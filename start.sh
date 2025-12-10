#!/bin/bash

echo "🍳 Starting Recipe AI Assistant..."

# Start Ollama in background
echo "Starting Ollama..."
ollama serve &
sleep 3

# Start ChromaDB server
echo "Starting ChromaDB server..."
source venv/bin/activate
python chroma_server.py &
sleep 3

# Start Java backend
echo "Starting Java backend..."
cd recipe-assistant-java
mvn spring-boot:run &

echo "✓ All services started!"
echo "Access terminal UI: python terminal_chat.py"
echo "Access API: http://localhost:8080/api/recipes"

