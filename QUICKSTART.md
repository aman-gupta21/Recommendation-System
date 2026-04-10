## Quick Start Guide

This guide will help you get the AI-powered e-commerce recommendation system up and running in minutes.

### Prerequisites

- Python 3.8+
- Node.js 14+
- npm or yarn
- Git

### 5-Minute Setup

#### 1. Backend Setup (Terminal 1)

```bash
# Navigate to backend directory
cd backend

# Install Python dependencies
pip install -r requirements.txt

# Create environment file
cp .env.example .env

# Run the Flask server
python app.py
```

Expected output:
```
WARNING in app.run_simple: This is a development server. Do not use it in a production deployment.
 * Running on http://127.0.0.1:5000
```

#### 2. Frontend Setup (Terminal 2)

```bash
# Navigate to frontend directory
cd frontend

# Install npm dependencies
npm install

# Start development server
npm start
```

Expected output:
```
On Your Network:  http://192.168.x.x:3000
```

#### 3. Access the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:5000/api

### First Steps

1. **Initialize Sample Data**
   ```bash
   # In a new terminal or browser, visit:
   curl -X POST http://localhost:5000/api/init-sample-data
   ```

2. **Create User Account**
   - Click "Register" on the website
   - Fill in email, username, password
   - Click "Register"

3. **Explore Features**
   - Browse products on home page
   - Click on a product to view details
   - Rate products you like
   - Check personalized recommendations

### Key Features to Try

#### 1. Product Browsing
- Navigate to home page
- Filter by category, brand, or price
- Search for specific products
- View trending products

#### 2. Recommendations
- Login with your account
- Rate several products (1-5 stars)
- Go back to home page
- View "Recommended For You" section
- Recommendations improve as you rate more products

#### 3. Product Details
- Click on any product
- View full details and specifications
- Check similar products
- Leave a rating and review

#### 4. User Profile
- View current user info (click user icon)
- See your rating history
- Access your recommendations

### Project Structure

```
Backend:
├── app.py                      # Main Flask application
├── config.py                   # Configuration settings
├── models/database.py          # Database models
├── algorithms/recommender.py   # Recommendation Engine
├── routes/
│   ├── auth.py                # Authentication endpoints
│   ├── products.py            # Product endpoints
│   └── recommendations.py     # Recommendation endpoints
└── services/
    └── google_shopping_service.py  # Google API integration

Frontend:
├── src/
│   ├── App.jsx                # Main app component
│   ├── pages/                 # Page components
│   │   ├── HomePage.jsx
│   │   ├── LoginPage.jsx
│   │   ├── RegisterPage.jsx
│   │   └── ProductDetailPage.jsx
│   ├── components/            # Reusable components
│   │   ├── Navbar.jsx
│   │   ├── ProductCard.jsx
│   │   ├── ProductGrid.jsx
│   │   └── Loading.jsx
│   └── services/
│       └── api.js            # API client
└── public/
    └── index.html
```

### Common Commands

```bash
# Backend
pip install -r requirements.txt    # Install dependencies
python app.py                      # Run server
python app.py --port 5001          # Run on different port

# Frontend
npm install                        # Install dependencies
npm start                          # Start dev server
npm run build                      # Build for production
npm test                           # Run tests

# Database
python -c "from app import create_app; app = create_app(); app.test_client().post('/api/init-sample-data')"  # Load sample data
```

### Environment Variables

Backend `.env` file:
```
FLASK_ENV=development
SECRET_KEY=dev-secret-key-change-in-production
JWT_SECRET=jwt-secret-key
DATABASE_URL=sqlite:///recommendation_system.db
```

Frontend `.env` file:
```
REACT_APP_API_URL=http://localhost:5000/api
```

### Troubleshooting

**Port Already in Use**
```bash
# Linux/Mac: Find process on port
lsof -i :5000

# Windows: Find process on port
netstat -ano | findstr :5000

# Kill process (Linux/Mac)
kill -9 <PID>

# Kill process (Windows)
taskkill /PID <PID> /F
```

**Module Not Found**
```bash
# Clear and reinstall
pip install -r requirements.txt --force-reinstall
npm install --force
```

**Database Lock Error**
```bash
# Remove old database
rm recommendation_system.db
# Restart application
```

### API Testing

Use curl or Postman to test endpoints:

```bash
# Health check
curl http://localhost:5000/api/health

# Register user
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "username": "testuser",
    "password": "password123",
    "first_name": "Test",
    "last_name": "User"
  }'

# Login
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "password123"
  }'

# Get products
curl http://localhost:5000/api/products

# Get categories
curl http://localhost:5000/api/products/categories
```

### Next Steps

1. **Customize Recommendations**
   - Edit `COLLABORATIVE_WEIGHT` and `CONTENT_WEIGHT` in `backend/config.py`
   - Experiment with different weights to optimize results

2. **Add More Products**
   - Integrate with Google Shopping API
   - Or add products manually via database

3. **Improve UI**
   - Customize Tailwind CSS in `frontend/src/index.css`
   - Add more components and pages

4. **Deploy**
   - Backend: Heroku, AWS, DigitalOcean
   - Frontend: Vercel, Netlify, GitHub Pages

### Support

For detailed documentation, see [README.md](../README.md)

Enjoy your recommendation system! 🚀
