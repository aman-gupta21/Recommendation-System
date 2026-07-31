# Recommendation-System

# ¸ AI-Powered E-Commerce Recommendation System

A full-stack recommendation system that searches and compares products across **7 major e-commerce platforms** with AI-driven personalized recommendations.

## âœ¨ Key Features

### ðŸŽ¯ Core Capabilities
- **Multi-Platform Shopping**: Amazon, Flipkart, eBay, Walmart, AliExpress, Best Buy, Target
- **Price Comparison**: View same product on different websites with real-time price variations
- **Smart Search**: Full-text search with instant price comparison grid
- **AI Recommendations**: Hybrid algorithm (50% collaborative + 50% content-based filtering)
- **Professional UI**: React 18 + Tailwind CSS + 600+ lines custom CSS with 15+ animations
- **Responsive Design**: Mobile-first approach with automatic layout adaptation 
- **User Authentication**: JWT-based with 30-day token expiration

### ðŸ“Š Advanced Features
- **Price Tracking**: Â±15% price variation detection across platforms
- **Product Grouping**: Same product automatically consolidated across websites 
- **Dynamic Badges**: Website-specific color coding for easy identification     
- **Direct Purchase Links**: Click to buy directly on selected platform
- **Loading States**: Smooth animations and skeleton loading
- **Accessibility**: WCAG compliant with focus states and semantic HTML

## âš¡ Quick Start

### Prerequisites
- Python 3.13+
- Node.js 14+
- npm

### Installation (2 minutes)

**1. Backend:**
`ash
cd backend
pip install -r requirements.txt
python app.py  # Runs on http://localhost:5000
`

**2. Frontend:**
`ash
cd frontend
npm install --legacy-peer-deps
npm start  # Runs on http://localhost:3000
`

**3. Initialize Data:**
Visit: http://localhost:5000/api/init-sample-data

### ðŸ”¥ Try These Features
1. **Search**: Type "Electronics", "TechBrand", or "StyleCo" in search bar      
2. **Compare Prices**: Click on product to see all websites and prices
3. **View Details**: Click product card for full information and similar products
4. **Browse**: Explore recommendations and trending products on homepage        

## ðŸ“± Sample Data

**100 Products** across **7 Websites**:
- 56 unique products
- Each appears on 4-5 different websites
- Â±15% price variation per platform

**Example**: "StyleCo Electronics"
`
Flipkart:     .50 âœ“ Best Price
AliExpress:   .50
eBay:         .50
Best Buy:     .50
Walmart:      .50
`

## Tech Stack

### Backend
- **Framework**: Flask
- **Database**: SQLAlchemy (SQLite/PostgreSQL)
- **ML Libraries**: scikit-learn, pandas, numpy, scipy
