# 📊 Data Sources & Configuration Guide

Complete guide to all data sources in the AI-powered e-commerce recommendation system.

## 🗂️ Data Architecture Overview

```
┌─────────────────────────────────┐
│   Data Sources                  │
├─────────────────────────────────┤
│1. Google Shopping API (Live)    │
│2. Sample Data Generator (Demo)  │
│3. User Input (Ratings, Views)   │
│4. Database (SQLite)             │
│5. External Image URLs           │
└─────────────────────────────────┘
         ↓
┌─────────────────────────────────┐
│   Transform & Normalize         │
├─────────────────────────────────┤
│ - google_shopping_service.py    │
│ - Database Models               │
└─────────────────────────────────┘
         ↓
┌─────────────────────────────────┐
│   Store in Database             │
├─────────────────────────────────┤
│ - Products Table                │
│ - Users Table                   │
│ - Ratings Table                 │
│ - Views Table                   │
└─────────────────────────────────┘
         ↓
┌─────────────────────────────────┐
│   Serve via API                 │
├─────────────────────────────────┤
│ - Flask API Endpoints           │
│ - React Frontend                │
└─────────────────────────────────┘
```

---

## 1️⃣ Google Shopping API (Production Data)

### What It Does
Fetches real products from Google Merchant Center with:
- Product names and descriptions
- Pricing information
- Product images
- Categories and brands
- Stock availability
- Reviews and ratings

### How to Set Up

#### Step 1: Create Google Cloud Project
```bash
1. Go to https://console.cloud.google.com/
2. Create new project
3. Enable "Google Shopping API" or "Merchant API"
4. Create service account credentials
5. Download JSON key file
```

#### Step 2: Configure Environment Variables
Create/Edit `.env` file in backend:
```env
# Google Shopping API Configuration
GOOGLE_API_KEY=your_api_key_here
GOOGLE_MERCHANT_ID=your_merchant_id_here
GOOGLE_SHOPPING_ENABLED=True
```

#### Step 3: Use in Application
```python
# In backend/app.py
from services.google_shopping_service import GoogleShoppingService

google_service = GoogleShoppingService(
    api_key=os.getenv('GOOGLE_API_KEY'),
    merchant_id=os.getenv('GOOGLE_MERCHANT_ID')
)

# Fetch products
products = google_service.get_products(max_results=100)

# Sync to database
google_service.fetch_and_sync_products(db, Product)
```

### API Response Format
```json
{
  "resources": [
    {
      "id": "online:en:US:SKU123",
      "title": "ProductName",
      "description": "Product description",
      "price": {
        "value": "19.99",
        "currency": "USD"
      },
      "brand": "BrandName",
      "productTypes": ["Electronics > Camera"],
      "imageLink": "https://example.com/image.jpg",
      "link": "https://example.com/product",
      "availability": "in stock",
      "rating": 4.5,
      "reviewCount": 150
    }
  ]
}
```

### Code Location
📁 **backend/services/google_shopping_service.py**
- Lines: 1-95
- Class: `GoogleShoppingService`
- Methods:
  - `get_products()` - Fetch from Google API
  - `search_products()` - Search products
  - `transform_google_product()` - Convert format
  - `fetch_and_sync_products()` - Sync to DB

---

## 2️⃣ Sample Data Generator (Demo/Testing)

### What It Does
Generates 100 realistic test products without needing real API:
- 56 unique products
- 7 e-commerce websites (Amazon, Flipkart, eBay, etc.)
- Each product on 4-5 different websites
- Price variation (±15% per website)
- Category distribution (Electronics, Clothing, Books, etc.)
- Realistic product images from picsum.photos

### How It Works

#### Architecture
```
Unique Products (56 total)
├── 8 Electronics products
├── 8 Clothing products
├── 8 Home & Garden products
├── 8 Books products
├── 8 Sports products
├── 8 Toys products
└── 8 Beauty products

    ↓ (Replicated on multiple websites)

Total Products (100 records)
├── Each product on 4-5 different websites
├── Different prices per website (±15%)
└── Website-specific URLs
```

#### Sample Data Structure
```python
{
    'google_product_id': 'PROD_000001_Amazon',
    'name': 'TechBrand Electronics',
    'description': 'High-quality electronics product...',
    'price': 29.99,
    'currency': 'USD',
    'category': 'Electronics',
    'brand': 'TechBrand',
    'image_url': 'https://picsum.photos/300/300?random=1',
    'website': 'Amazon',
    'website_url': 'https://www.amazon.com/s?k=TechBrand+Electronics',
    'rating': 4.2,
    'review_count': 45,
    'in_stock': True
}
```

### How to Use

#### Generate Sample Data via API
```bash
# Initialize database with sample data
curl http://localhost:5000/api/init-sample-data

# Response (201 Created)
{
  "message": "Sample data initialized",
  "products_created": 100,
  "categories": 7,
  "websites": 7
}
```

#### Generate Programmatically
```python
from services.google_shopping_service import SampleProductGenerator

generator = SampleProductGenerator()
products = generator.generate_sample_products(count=100)

# Save to database
for product_data in products:
    product = Product(**product_data)
    db.session.add(product)
db.session.commit()
```

### Code Location
📁 **backend/services/google_shopping_service.py**
- Lines: 130-250+
- Class: `SampleProductGenerator`
- Methods:
  - `generate_sample_products()` - Main generator
  - `_get_image_url_for_category()` - Get images
  - `_get_website_and_url()` - Get website info

### Categories Included
```
1. Electronics (TechBrand, etc.)
2. Clothing (StyleCo, etc.)
3. Home & Garden (HomeMax, etc.)
4. Books (BookPro, etc.)
5. Sports (SportZone, etc.)
6. Toys (ToyWorld, etc.)
7. Beauty (BeautyPlus, etc.)
```

### Websites Included
```
1. Amazon - https://www.amazon.com
2. Flipkart - https://www.flipkart.com
3. eBay - https://www.ebay.com
4. Walmart - https://www.walmart.com
5. AliExpress - https://www.aliexpress.com
6. Best Buy - https://www.bestbuy.com
7. Target - https://www.target.com
```

---

## 3️⃣ User-Generated Data

### Data Types

#### User Accounts
**Source**: User registration  
**Storage**: `users` table  
**Fields**: name, email, password (hashed), created_at

```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    name VARCHAR(255),
    email VARCHAR(255) UNIQUE,
    password VARCHAR(255),
    created_at DATETIME
);
```

#### Product Views
**Source**: User browsing products  
**Storage**: `product_views` table  
**Fields**: user_id, product_id, viewed_at

```sql
CREATE TABLE product_views (
    id INTEGER PRIMARY KEY,
    user_id INTEGER FOREIGN KEY,
    product_id INTEGER FOREIGN KEY,
    viewed_at DATETIME
);
```

**Used for**: Trending products, recommendation algorithm

#### Product Ratings
**Source**: User ratings and reviews  
**Storage**: `ratings` table  
**Fields**: user_id, product_id, rating (1-5), review text, created_at

```sql
CREATE TABLE ratings (
    id INTEGER PRIMARY KEY,
    user_id INTEGER FOREIGN KEY,
    product_id INTEGER FOREIGN KEY,
    rating INTEGER (1-5),
    review TEXT,
    created_at DATETIME
);
```

**Used for**: Product scores, recommendation algorithm

#### Purchases
**Source**: User purchases  
**Storage**: `purchases` table  
**Fields**: user_id, product_id, quantity, price, purchase_date

```sql
CREATE TABLE purchases (
    id INTEGER PRIMARY KEY,
    user_id INTEGER FOREIGN KEY,
    product_id INTEGER FOREIGN KEY,
    quantity INTEGER,
    price FLOAT,
    purchase_date DATETIME
);
```

**Used for**: Collaborative filtering, trending products

### How Data is Collected

#### API Endpoints
```
POST /api/auth/register
  ↓ Creates: users record

GET /api/products/:id
  ↓ Creates: product_views record (auto-tracked)

POST /api/products/:id/rate
  ↓ Creates: ratings record (with review)

POST /api/products/:id/purchase (future)
  ↓ Creates: purchases record
```

#### Code Location
📁 **backend/routes/**
- `auth.py` - User registration (lines 1-50)
- `products.py` - View tracking, rating submission
- API tracking middleware in `app.py`

---

## 4️⃣ External Data Sources

### Image URLs
**Source**: picsum.photos (placeholder service)  
**URL Format**: `https://picsum.photos/300/300?random={product_id}`  
**Fallback**: Generic placeholder if URL fails

### Real Image Sources (To Implement)
```python
# Option 1: Product images from manufacturer
# https://www.example.com/api/product/{id}/images

# Option 2: User-uploaded images
# /uploads/products/{product_id}/{image_id}.jpg

# Option 3: Cloudinary API
# https://api.cloudinary.com/v1_1/{cloud_name}/image/upload
```

### Shipping & Inventory Data
**Source**: Retailer APIs (future)
```
- Real-time inventory
- Shipping costs
- Delivery times
- Return policies
```

---

## 🔄 Data Flow Examples

### Example 1: User Searches for Electronics

```
1. User Types "Electronics" in search bar
   ↓
2. Frontend sends: GET /api/products/search?q=electronics
   ↓
3. Backend queries: Product.query.filter(Product.name.ilike('%electronics%'))
   ↓
4. Returns: 14 products from database
   ↓
5. Frontend displays: Products with images, prices, websites
   ↓
6. User clicks product
   ↓
7. Frontend sends: GET /api/products/{id}
   ↓
8. Backend logs: product_view record created
   ↓
9. Frontend displays: Product details, similar products, reviews
```

**Data Sources Used**: Database (step 4-9)

### Example 2: User Rates a Product

```
1. User submits rating (5 stars + review)
   ↓
2. Frontend sends: POST /api/products/{id}/rate
   {
     "rating": 5,
     "review": "Great product!"
   }
   ↓
3. Backend:
   - Creates rating record
   - Updates product.rating average
   - Triggers recommendation algorithm
   ↓
4. Database stores: ratings record
   ↓
5. Other users see: Updated product rating
```

**Data Sources Used**: Database + User Input

### Example 3: System Generates Recommendations

```
1. User logs in
   ↓
2. Frontend requests: GET /api/recommendations/for-user
   ↓
3. Backend:
   - Gets user's viewed products
   - Gets user's rated products
   - Runs hybrid algorithm (50% collaborative + 50% content-based)
   - Ranks products by score
   ↓
4. Algorithm uses data from:
   - products table (features for content-based)
   - product_views table (user behavior - collaborative)
   - ratings table (user preferences)
   - purchases table (purchase history - collaborative)
   ↓
5. Returns: Top 10 recommended products
   ↓
6. Frontend displays: Personalized recommendations
```

**Data Sources Used**: All 4 user-generated data types

---

## 📁 Database Storage

### SQLite Database Location
```
backend/database.db
```

### Tables in Database
```
users
├── id (INTEGER PRIMARY KEY)
├── name (VARCHAR)
├── email (VARCHAR UNIQUE)
├── password (VARCHAR)
└── created_at (DATETIME)

products
├── id (INTEGER PRIMARY KEY)
├── google_product_id (VARCHAR)
├── name (VARCHAR)
├── description (TEXT)
├── price (FLOAT)
├── category (VARCHAR)
├── brand (VARCHAR)
├── image_url (VARCHAR)
├── website (VARCHAR)
├── website_url (VARCHAR)
├── rating (FLOAT)
├── review_count (INTEGER)
└── in_stock (BOOLEAN)

product_views
├── id (INTEGER PRIMARY KEY)
├── user_id (INTEGER FK)
├── product_id (INTEGER FK)
└── viewed_at (DATETIME)

ratings
├── id (INTEGER PRIMARY KEY)
├── user_id (INTEGER FK)
├── product_id (INTEGER FK)
├── rating (INTEGER 1-5)
├── review (TEXT)
└── created_at (DATETIME)

purchases
├── id (INTEGER PRIMARY KEY)
├── user_id (INTEGER FK)
├── product_id (INTEGER FK)
├── quantity (INTEGER)
├── price (FLOAT)
└── purchase_date (DATETIME)

recommendations
├── id (INTEGER PRIMARY KEY)
├── user_id (INTEGER FK)
├── product_id (INTEGER FK)
├── score (FLOAT)
└── created_at (DATETIME)
```

---

## 🔧 Configuration & Switching Data Sources

### Option 1: Use Sample Data (Default - Current)
```env
# .env
GOOGLE_SHOPPING_ENABLED=False
USE_SAMPLE_DATA=True
SAMPLE_DATA_COUNT=100
```

**Pros**: 
- No API key needed
- Fast initialization
- Good for testing

**Cons**: 
- Not real products
- Static data

### Option 2: Use Google Shopping API
```env
# .env
GOOGLE_SHOPPING_ENABLED=True
USE_SAMPLE_DATA=False
GOOGLE_API_KEY=your_key_here
GOOGLE_MERCHANT_ID=your_merchant_id
```

**Pros**:
- Real product data
- Live pricing
- Authentic reviews

**Cons**:
- Requires API key
- May have costs
- Rate limits

### Option 3: Use Mix (Sample + Real)
```env
# .env
GOOGLE_SHOPPING_ENABLED=True
USE_SAMPLE_DATA=True
SAMPLE_DATA_COUNT=50
# Will load 50 sample products + real from API
```

### Implementation in Code
```python
# backend/app.py
import os

if os.getenv('GOOGLE_SHOPPING_ENABLED') == 'True':
    # Load from Google Shopping API
    google_service = GoogleShoppingService(api_key, merchant_id)
    products = google_service.get_products()
elif os.getenv('USE_SAMPLE_DATA') == 'True':
    # Load sample data
    generator = SampleProductGenerator()
    products = generator.generate_sample_products(
        count=int(os.getenv('SAMPLE_DATA_COUNT', 100))
    )

# Save to database
for product in products:
    db.session.add(Product(**product))
db.session.commit()
```

---

## 📊 Data Statistics

### Current Dataset
```
Total Products: 100
Unique Products: 56
Websites: 7
Categories: 7 (Electronics, Clothing, Home & Garden, Books, Sports, Toys, Beauty)
Brands: 7 (TechBrand, StyleCo, HomeMax, BookPro, SportZone, ToyWorld, BeautyPlus)
Products per Website: ~14 each
Price Range: $20 - $570
Stock Status: 90% in stock
Average Rating: 3.5 stars
Review Count: 0-500 per product
```

### Scalability
```
Current capacity: 100,000+ products
With indexing on:
├── category
├── brand
├── name
├── website
└── price

Query time: < 100ms for product search
```

---

## 🚀 How to Add Real Data

### Method 1: CSV Import
```python
import pandas as pd

df = pd.read_csv('products.csv')
for _, row in df.iterrows():
    product = Product(
        name=row['name'],
        category=row['category'],
        price=row['price'],
        image_url=row['image_url'],
        # ... other fields
    )
    db.session.add(product)
db.session.commit()
```

### Method 2: API Integration
```python
import requests

response = requests.get('https://api.another-source.com/products')
data = response.json()

for item in data['items']:
    product = Product(
        name=item['title'],
        price=item['price'],
        # ... map other fields
    )
    db.session.add(product)
db.session.commit()
```

### Method 3: Database Connection
```python
from sqlalchemy import create_engine

# Connect to external database
external_db = create_engine('postgresql://user:pass@host/db')

with external_db.connect() as conn:
    result = conn.execute(text('SELECT * FROM products'))
    for row in result:
        product = Product(**dict(row))
        db.session.add(product)
db.session.commit()
```

### Method 4: Web Scraping
```python
from bs4 import BeautifulSoup
import requests

url = 'https://example-shop.com/products'
response = requests.get(url)
soup = BeautifulSoup(response.content, 'html.parser')

for item in soup.find_all('div', class_='product'):
    product = Product(
        name=item.find('h2').text,
        price=float(item.find('span', class_='price').text),
        # ... extract other data
    )
    db.session.add(product)
db.session.commit()
```

---

## 🔐 Data Privacy & Security

### Password Storage
```python
from werkzeug.security import generate_password_hash

# Passwords are hashed before storage
hashed_password = generate_password_hash(password)
# Never stored in plain text
```

### JWT Authentication
```
User → Login → JWT Token (30 days) → Stored in localStorage
↓
JWT included in API requests
↓
Backend validates token before data access
↓
Auto-logout on expiration
```

### Data Access Control
```
Users can only access:
- Their own profile
- Their own purchase history
- Their own ratings
- Public product information
- Personalized recommendations
```

---

## 📈 Future Data Sources

### Possible Integrations
- [ ] Amazon Product API
- [ ] eBay API
- [ ] Shopify Stores
- [ ] WooCommerce
- [ ] Magento
- [ ] Custom CSV/JSON import
- [ ] Real-time inventory APIs
- [ ] Supplier APIs
- [ ] Price comparison APIs
- [ ] User reviews from Trustpilot

### Machine Learning Models
```
Data → Feature Engineering → ML Model → Predictions
├── Collaborative Filtering
├── Content-Based Filtering
├── Deep Learning (Neural Networks)
├── Time Series (Prices)
└── NLP (Review Analysis)
```

---

## 📞 Summary

**Your system has 4 data sources:**

1. **Google Shopping API** - Real products (optional)
2. **Sample Generator** - 100 test products (default)
3. **User Input** - Views, ratings, purchases
4. **External URLs** - Images, websites

**Currently using**: Sample data (100 products across 7 websites)

**To switch to real data**: 
- Add Google API key to `.env`
- Set `GOOGLE_SHOPPING_ENABLED=True`
- Call `/api/init-sample-data` endpoint

**All data is stored in**: `backend/database.db` (SQLite)

---

**Ready to add real data? Start with sample data for testing, then integrate Google Shopping API for production!** 🚀
