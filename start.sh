#!/bin/bash
# Simple startup script for the recommendation system

echo "Starting E-Commerce Recommendation System..."

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check Python
echo -e "${YELLOW}[1/4]${NC} Checking Python..."
if ! command -v python &> /dev/null; then
    echo -e "${RED}Python not found. Please install Python 3.8+${NC}"
    exit 1
fi
echo -e "${GREEN}✓ Python found${NC}"

# Check Node.js
echo -e "${YELLOW}[2/4]${NC} Checking Node.js..."
if ! command -v node &> /dev/null; then
    echo -e "${RED}Node.js not found. Please install Node.js 14+${NC}"
    exit 1
fi
echo -e "${GREEN}✓ Node.js found${NC}"

# Start Backend
echo -e "${YELLOW}[3/4]${NC} Starting Backend..."
cd backend
pip install -q -r requirements.txt
python app.py &
BACKEND_PID=$!
echo -e "${GREEN}✓ Backend started (PID: $BACKEND_PID)${NC}"

# Start Frontend
echo -e "${YELLOW}[4/4]${NC} Starting Frontend..."
cd ../frontend
npm install -q
npm start &
FRONTEND_PID=$!
echo -e "${GREEN}✓ Frontend started (PID: $FRONTEND_PID)${NC}"

echo -e "\n${GREEN}System is running!${NC}"
echo -e "Backend: ${GREEN}http://localhost:5000${NC}"
echo -e "Frontend: ${GREEN}http://localhost:3000${NC}"
echo -e "\nPress Ctrl+C to stop"

trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; echo 'System stopped'" EXIT

wait
