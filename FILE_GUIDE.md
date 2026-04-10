# File Guide & Navigation

Complete guide to all files and their purposes in the e-commerce recommendation system.

## 📚 Documentation Files

### Getting Started
- **[README.md](README.md)** - Main documentation with features, architecture, and setup
- **[QUICKSTART.md](QUICKSTART.md)** - 5-minute setup guide for developers
- **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Project overview and statistics

### Detailed Guides
- **[docs/ALGORITHM.md](docs/ALGORITHM.md)** - Deep dive into recommendation algorithms
- **[docs/DEPLOYMENT.md](docs/DEPLOYMENT.md)** - Production deployment guide

## 🔧 Backend Files

### Configuration
- **[backend/requirements.txt](backend/requirements.txt)** - Python package dependencies
- **[backend/config.py](backend/config.py)** - Flask configuration settings
- **[backend/.env.example](backend/.env.example)** - Environment variables template

### Core Application
- **[backend/app.py](backend/app.py)** - Main Flask application entry point
- **[backend/models/database.py](backend/models/database.py)** - Database models definition

### Database Models
```
- User: User accounts and profiles
- Product: E-commerce products
- Purchase: Purchase transactions
- Rating: Product ratings and reviews
- ProductView: User product view tracking
- Recommendation: Cached recommendations
```

### API Routes
- **[backend/routes/auth.py](backend/routes/auth.py)** - Authentication endpoints
  - POST /api/auth/register
  - POST /api/auth/login
  - GET /api/auth/me

- **[backend/routes/products.py](backend/routes/products.py)** - Product endpoints
  - GET /api/products (with filtering)
  - GET /api/products/{id}
  - GET /api/products/{id}/similar
  - GET /api/products/categories
  - GET /api/products/brands
  - POST /api/products/{id}/rate

- **[backend/routes/recommendations.py](backend/routes/recommendations.py)** - Recommendation endpoints
  - GET /api/recommendations/for-user
  - GET /api/recommendations/trending
  - GET /api/recommendations/similar/{id}
  - POST /api/recommendations/track-view

### Algorithms & Services
- **[backend/algorithms/recommender.py](backend/algorithms/recommender.py)** - Hybrid recommendation engine
  - HybridRecommender class
  - Collaborative filtering
  - Content-based filtering
  - Feature extraction

- **[backend/services/google_shopping_service.py](backend/services/google_shopping_service.py)** - Google Shopping integration
  - GoogleShoppingService for API calls
  - Product transformation
  - SampleProductGenerator for testing

## 🎨 Frontend Files

### Configuration
- **[frontend/package.json](frontend/package.json)** - npm dependencies and scripts

### Core Application
- **[frontend/src/App.jsx](frontend/src/App.jsx)** - Main React component with routing
- **[frontend/src/index.jsx](frontend/src/index.jsx)** - ReactDOM entry point
- **[frontend/src/index.css](frontend/src/index.css)** - Global CSS with Tailwind
- **[frontend/public/index.html](frontend/public/index.html)** - HTML template

### API Client
- **[frontend/src/services/api.js](frontend/src/services/api.js)** - Axios API client wrapper

### Components
Reusable UI components:

- **[frontend/src/components/Navbar.jsx](frontend/src/components/Navbar.jsx)** - Navigation bar
  - Links to main sections
  - User authentication state
  - Mobile menu

- **[frontend/src/components/ProductCard.jsx](frontend/src/components/ProductCard.jsx)** - Product display card
  - Product image
  - Name and rating
  - Price and stock status

- **[frontend/src/components/ProductGrid.jsx](frontend/src/components/ProductGrid.jsx)** - Product listing grid
  - Pagination
  - Filtering
  - Responsive layout

- **[frontend/src/components/Loading.jsx](frontend/src/components/Loading.jsx)** - Loading spinner

### Pages
Full page components:

- **[frontend/src/pages/HomePage.jsx](frontend/src/pages/HomePage.jsx)** - Home page
  - Personalized recommendations section
  - Trending products section
  - All products grid

- **[frontend/src/pages/LoginPage.jsx](frontend/src/pages/LoginPage.jsx)** - User login
  - Email and password form
  - Error handling
  - Registration link

- **[frontend/src/pages/RegisterPage.jsx](frontend/src/pages/RegisterPage.jsx)** - User registration
  - Complete user profile form
  - Email validation
  - Login link

- **[frontend/src/pages/ProductDetailPage.jsx](frontend/src/pages/ProductDetailPage.jsx)** - Product details
  - Large product image
  - Full description
  - Similar products
  - Rating submission form

## 🚀 Startup Scripts

- **[start.sh](start.sh)** - Linux/Mac automated startup
- **[start.bat](start.bat)** - Windows automated startup

## 📊 Data Flow

### User Registration & Login Flow
```
Frontend (RegisterPage) 
  → POST /api/auth/register 
  → Backend (auth.py) 
  → Database (User model) 
  → JWT Token generated
```

### Product Browsing Flow
```
Frontend (ProductGrid)
  → GET /api/products?filters
  → Backend (products.py)
  → Database (Product model)
  → JSON response with products
```

### Recommendation Flow
```
User rates products
  → POST /api/products/{id}/rate
  → Frontend (ProductDetailPage)
  → Backend (products.py)
  → Database (Rating model)
  
Later, user visits homepage
  → GET /api/recommendations/for-user
  → Backend (recommendations.py)
  → Hybrid algorithm (recommender.py)
  → Returns personalized recommendations
```

### Product View Tracking
```
User views product
  → Frontend (ProductDetailPage)
  → POST /api/recommendations/track-view
  → Backend (recommendations.py)
  → Database (ProductView model)
```

## 🔄 API Endpoint Map

### Authentication (auth.py)
|Method|Endpoint|Purpose|Auth|
|------|--------|-------|-----|
|POST|/auth/register|Create user account|No|
|POST|/auth/login|User login|No|
|GET|/auth/me|Get current user|Yes|

### Products (products.py)
|Method|Endpoint|Purpose|Auth|
|------|--------|-------|-----|
|GET|/products|List all products|No|
|GET|/products/{id}|Get single product|No|
|GET|/products/{id}/similar|Get similar products|No|
|GET|/products/categories|Get all categories|No|
|GET|/products/brands|Get all brands|No|
|POST|/products/{id}/rate|Rate a product|Yes|

### Recommendations (recommendations.py)
|Method|Endpoint|Purpose|Auth|
|------|--------|-------|-----|
|GET|/recommendations/for-user|Get personalized recs|Yes|
|GET|/recommendations/trending|Get trending products|No|
|GET|/recommendations/similar/{id}|Get similar products|No|
|POST|/recommendations/track-view|Track product view|Yes|

## 📝 File Statistics

### Backend
- Python files: 6
- Total lines: ~1,500
- Database models: 6
- API endpoints: 15

### Frontend
- JavaScript/JSX files: 12
- Total lines: ~800
- React components: 5
- React pages: 4

### Documentation
- Markdown files: 5
- Total documentation: ~3,500 lines

### Configuration
- Config files: 4
- Startup scripts: 2

## 🔍 Quick File Finding Guide

**Looking for...**

- **How to start**: See [QUICKSTART.md](QUICKSTART.md)
- **Database structure**: See [backend/models/database.py](backend/models/database.py)
- **API documentation**: See [README.md](README.md#api-documentation)
- **Recommendation algorithm**: See [docs/ALGORITHM.md](docs/ALGORITHM.md)
- **Deployment**: See [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md)
- **Product browsing code**: See [frontend/src/pages/HomePage.jsx](frontend/src/pages/HomePage.jsx)
- **User authentication**: See [backend/routes/auth.py](backend/routes/auth.py)
- **Product API**: See [backend/routes/products.py](backend/routes/products.py)
- **Recommendation engine**: See [backend/algorithms/recommender.py](backend/algorithms/recommender.py)
- **Google Shopping**: See [backend/services/google_shopping_service.py](backend/services/google_shopping_service.py)

## 🔄 Dependencies

### Backend Dependencies (requirements.txt)
```
Flask 2.3.3              # Web framework
SQLAlchemy 3.0.5         # Database ORM
pandas 2.0.3             # Data analysis
scikit-learn 1.3.1       # Machine learning
PyJWT 2.8.1              # JWT authentication
requests 2.31.0          # HTTP client
```

### Frontend Dependencies (package.json)
```
React 18.2.0             # UI framework
React Router v6          # Client routing
Axios 1.4.0              # HTTP client
Tailwind CSS 3.3.2       # CSS framework
React Icons 4.11.0       # Icon library
```

## 🎓 Learning Path

1. **Understand the System**
   - Read [README.md](README.md)
   - Check [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)

2. **Set Up Locally**
   - Follow [QUICKSTART.md](QUICKSTART.md)
   - Run startup script or manual setup

3. **Explore APIs**
   - Review API endpoints in [README.md](README.md#api-documentation)
   - Test with curl or Postman

4. **Understand the Algorithm**
   - Deep dive into [docs/ALGORITHM.md](docs/ALGORITHM.md)
   - Review [backend/algorithms/recommender.py](backend/algorithms/recommender.py)

5. **Customize & Deploy**
   - Review [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md)
   - Deploy to your platform
   - Monitor and optimize

## 📌 Important Notes

- **Google Shopping Setup**: Not required for local testing, sample data generator provided
- **Database**: SQLite for development, switch to PostgreSQL for production
- **Authentication**: JWT tokens expire after 30 days (configurable in config.py)
- **Recommendations**: Hybrid approach, configurable weights in config.py
- **Frontend Build**: Must build for production with `npm run build`

---

Explore the codebase with this guide! Each file serves a specific purpose in the system. 🗺️
