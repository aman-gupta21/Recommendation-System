# 🛍️ AI-Powered E-Commerce Recommendation System

A full-stack recommendation system that searches and compares products across **7 major e-commerce platforms** with AI-driven personalized recommendations.

## ✨ Key Features

### 🎯 Core Capabilities
- **Multi-Platform Shopping**: Amazon, Flipkart, eBay, Walmart, AliExpress, Best Buy, Target
- **Price Comparison**: View same product on different websites with real-time price variations
- **Smart Search**: Full-text search with instant price comparison grid
- **AI Recommendations**: Hybrid algorithm (50% collaborative + 50% content-based filtering)
- **Professional UI**: React 18 + Tailwind CSS + 600+ lines custom CSS with 15+ animations
- **Responsive Design**: Mobile-first approach with automatic layout adaptation
- **User Authentication**: JWT-based with 30-day token expiration

### 📊 Advanced Features
- **Price Tracking**: ±15% price variation detection across platforms
- **Product Grouping**: Same product automatically consolidated across websites
- **Dynamic Badges**: Website-specific color coding for easy identification
- **Direct Purchase Links**: Click to buy directly on selected platform
- **Loading States**: Smooth animations and skeleton loading
- **Accessibility**: WCAG compliant with focus states and semantic HTML

## ⚡ Quick Start

### Prerequisites
- Python 3.13+
- Node.js 14+
- npm

### Installation (2 minutes)

**1. Backend:**
```bash
cd backend
pip install -r requirements.txt
python app.py  # Runs on http://localhost:5000
```

**2. Frontend:**
```bash
cd frontend
npm install --legacy-peer-deps
npm start  # Runs on http://localhost:3000
```

**3. Initialize Data:**
Visit: `http://localhost:5000/api/init-sample-data`

### 🔥 Try These Features
1. **Search**: Type "Electronics", "TechBrand", or "StyleCo" in search bar
2. **Compare Prices**: Click on product to see all websites and prices
3. **View Details**: Click product card for full information and similar products
4. **Browse**: Explore recommendations and trending products on homepage

## 📱 Sample Data

**100 Products** across **7 Websites**:
- 56 unique products
- Each appears on 4-5 different websites
- ±15% price variation per platform

**Example**: "StyleCo Electronics"
```
Flipkart:     $25.50 ✓ Best Price
AliExpress:   $25.50
eBay:         $28.50
Best Buy:     $28.50
Walmart:      $31.50
```

## Tech Stack

### Backend
- **Framework**: Flask
- **Database**: SQLAlchemy (SQLite/PostgreSQL)
- **ML Libraries**: scikit-learn, pandas, numpy, scipy
- **Authentication**: JWT (PyJWT)
- **API**: RESTful Flask API with CORS
- **Language**: Python 3.8+

### Frontend
- **Framework**: React 18
- **Routing**: React Router v6
- **HTTP Client**: Axios
- **Styling**: Tailwind CSS
- **Icons**: React Icons
- **Language**: JavaScript/JSX

## Project Structure

```
recommendation-system/
├── backend/
│   ├── models/
│   │   └── database.py          # Database models (User, Product, etc.)
│   ├── algorithms/
│   │   └── recommender.py       # Hybrid recommendation engine
│   ├── routes/
│   │   ├── auth.py              # Authentication endpoints
│   │   ├── products.py          # Product endpoints
│   │   └── recommendations.py   # Recommendation endpoints
│   ├── services/
│   │   └── google_shopping_service.py  # Google Shopping API integration
│   ├── app.py                   # Flask application
│   ├── config.py                # Configuration
│   ├── requirements.txt          # Python dependencies
│   └── .env.example             # Environment variables template
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Navbar.jsx
│   │   │   ├── ProductCard.jsx
│   │   │   ├── ProductGrid.jsx
│   │   │   └── Loading.jsx
│   │   ├── pages/
│   │   │   ├── HomePage.jsx
│   │   │   ├── LoginPage.jsx
│   │   │   ├── RegisterPage.jsx
│   │   │   └── ProductDetailPage.jsx
│   │   ├── services/
│   │   │   └── api.js           # API client
│   │   ├── App.jsx
│   │   ├── index.jsx
│   │   └── index.css
│   ├── public/
│   │   └── index.html
│   └── package.json
└── docs/
    └── README.md
```

## Installation & Setup

### Backend Setup

1. **Install Python dependencies:**
```bash
cd backend
pip install -r requirements.txt
```

2. **Configure environment variables:**
```bash
cp .env.example .env
# Edit .env and set your configuration
```

3. **Initialize database with sample data:**
```bash
python -c "from app import create_app; app = create_app(); app.test_client().post('/api/init-sample-data')"
```

4. **Run the Flask server:**
```bash
python app.py
```

The backend will start on `http://localhost:5000`

### Frontend Setup

1. **Install npm dependencies:**
```bash
cd frontend
npm install
```

2. **Create .env file (optional):**
```bash
echo "REACT_APP_API_URL=http://localhost:5000/api" > .env
```

3. **Start the development server:**
```bash
npm start
```

The frontend will start on `http://localhost:3000`

## API Documentation

### Authentication Endpoints

#### Register User
```
POST /api/auth/register
Content-Type: application/json

{
  "email": "user@example.com",
  "username": "username",
  "password": "password123",
  "first_name": "John",
  "last_name": "Doe"
}
```

#### Login
```
POST /api/auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "password123"
}
```

#### Get Current User
```
GET /api/auth/me
Authorization: Bearer <token>
```

### Product Endpoints

#### Get All Products
```
GET /api/products?page=1&per_page=20&category=Electronics&brand=TechBrand&search=phone
```

#### Get Single Product
```
GET /api/products/{id}
```

#### Get Categories
```
GET /api/products/categories
```

#### Get Brands
```
GET /api/products/brands
```

#### Rate Product
```
POST /api/products/{id}/rate
Authorization: Bearer <token>
Content-Type: application/json

{
  "rating": 5,
  "review": "Great product!"
}
```

### Recommendation Endpoints

#### Get Personalized Recommendations
```
GET /api/recommendations/for-user?count=10
Authorization: Bearer <token>
```

#### Get Trending Products
```
GET /api/recommendations/trending?count=10&period=7
```

#### Get Similar Products
```
GET /api/recommendations/similar/{product_id}
```

#### Track Product View
```
POST /api/recommendations/track-view
Authorization: Bearer <token>
Content-Type: application/json

{
  "product_id": 1,
  "time_spent": 30
}
```

## Recommendation Algorithm

### Hybrid Recommendation Approach

The system combines two complementary recommendation techniques:

1. **Collaborative Filtering**
   - Analyzes user-product interactions (purchases, ratings, views)
   - Finds similar users based on interaction patterns
   - Recommends products that similar users liked
   - Weight: 50% (configurable)

2. **Content-Based Filtering**
   - Analyzes product features (category, brand, description, price)
   - Uses TF-IDF vectorization for text features
   - Finds products similar to ones the user liked
   - Weight: 50% (configurable)

3. **Hybrid Score**
   - Combines both approaches with configurable weights
   - Filters out already purchased/rated items
   - Returns top N recommendations sorted by score

### Feature Extraction

**Product Features:**
- Category
- Brand
- Price range
- Description (TF-IDF vectorized)

**User Interaction Weights:**
- Purchase: 2.0 (highest weight)
- Rating: score / 5.0
- View: 0.5 (lowest weight)

## Configuration

Edit `backend/config.py` to configure:

```python
# Recommendation weights
COLLABORATIVE_WEIGHT = 0.5      # Weight for collaborative filtering
CONTENT_WEIGHT = 0.5            # Weight for content-based filtering

# Recommendation settings
MIN_RECOMMENDATIONS = 5         # Minimum recommendations to return
MAX_RECOMMENDATIONS = 20        # Maximum recommendations to return
SIMILARITY_THRESHOLD = 0.1      # Minimum similarity threshold

# Google Shopping API
GOOGLE_SHOPPING_API_KEY = 'your-key'
GOOGLE_MERCHANT_ID = 'your-merchant-id'

# Database
SQLALCHEMY_DATABASE_URI = 'sqlite:///recommendation_system.db'
```

## Usage

### 1. Register & Login
- Navigate to the application
- Register a new account or login with existing credentials

### 2. Browse Products
- Explore products by category, brand, or price range
- Use search to find specific products
- View detailed product information

### 3. Get Recommendations
- Rate and review products
- View personalized recommendations on the home page
- Check trending products
- Explore similar products

### 4. Track Activity
- The system automatically tracks:
  - Product views
  - Time spent on products
  - Purchases
  - Ratings and reviews

## Sample Data

The system includes a sample data generator for testing:

```bash
# Initialize with 100 sample products
curl -X POST http://localhost:5000/api/init-sample-data
```

This creates:
- 100 diverse products across 7 categories
- 7 different brands
- Products with various prices (20-500+)
- Random stock status

## Google Shopping Integration

### Setup Google Shopping API

1. **Create a Google Cloud Project**
   - Visit [Google Cloud Console](https://console.cloud.google.com)
   - Create a new project

2. **Enable Content API for Shopping**
   - Search for "Content API for Shopping"
   - Enable the API

3. **Create Service Account**
   - Create a service account with appropriate permissions
   - Download the JSON key file

4. **Set Environment Variables**
```bash
GOOGLE_SHOPPING_API_KEY=your-api-key
GOOGLE_MERCHANT_ID=your-merchant-id
```

5. **Sync Products**
```bash
# The system will sync products automatically
# Or manually via the API
```

## Performance Optimization

1. **Caching Recommendations**
   - Recommendations are cached in the database
   - Cache is regenerated when products are updated

2. **Database Indexing**
   - Strategic indexing on frequently queried columns:
     - User ID, Product ID
     - Category, Brand
     - Created timestamp

3. **Pagination**
   - Products are paginated (default 20 per page)
   - Reduces data transfer and response time

4. **Feature Extraction**
   - Product features are extracted once and cached
   - Similarity calculations are optimized with sparse matrices

## Error Handling

- All endpoints return JSON with appropriate HTTP status codes
- Error messages clearly describe the issue
- Comprehensive logging for debugging

## Security

- JWT-based authentication with expiration
- Password hashing (note: currently plaintext - use werkzeug in production)
- CORS configuration to prevent unauthorized access
- Input validation on all endpoints

## Future Enhancements

1. **Advanced ML Models**
   - Neural collaborative filtering
   - Deep learning for image-based recommendations
   - Reinforcement learning for ranking

2. **Features**
   - Wishlist functionality
   - Shopping cart
   - Order history
   - Product comparison
   - Reviews with images

3. **Analytics**
   - User engagement metrics
   - Revenue attribution
   - Recommendation effectiveness tracking
   - A/B testing framework

4. **Infrastructure**
   - Caching layer (Redis)
   - Message queue (Celery)
   - Real-time updates (WebSockets)
   - Docker containerization
   - Kubernetes deployment

## Troubleshooting

### Backend Issues

**Database error:**
```
# Reset database
rm recommendation_system.db
python app.py
```

**Module not found:**
```
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

**Port already in use:**
```
# Run on different port
python app.py --port 5001
```

### Frontend Issues

**API connection error:**
- Check if backend is running on correct port
- Verify `REACT_APP_API_URL` in .env

**Module not found:**
```
# Reinstall dependencies
npm install --force
```

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

This project is licensed under the MIT License.

## Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Check documentation
- Review API endpoint specifications

---

**Happy Recommending! 🎯**
