# 🌐 Fetching Real Data from Internet

Complete guide to integrate real e-commerce data from internet sources into your recommendation system.

## 🎯 Internet Data Sources Available

### 1️⃣ E-Commerce APIs (Recommended - Easiest)

#### Amazon Product Advertising API
```python
import boto3
from amazon.api import AmazonAPI

# Setup
AMAZON_ACCESS_KEY = 'your_access_key'
AMAZON_SECRET_KEY = 'your_secret_key'
AMAZON_ASSOCIATE_TAG = 'your_tag'

amazon = AmazonAPI(
    access_key=AMAZON_ACCESS_KEY,
    secret_key=AMAZON_SECRET_KEY,
    associate_tag=AMAZON_ASSOCIATE_TAG,
    region='US'
)

# Search products
products = amazon.search(Keywords='Electronics', SearchIndex='All')

for product in products:
    print({
        'title': product.title,
        'price': product.price_and_currency,
        'image': product.large_image_url,
        'rating': product.customer_reviews,
        'asin': product.asin
    })
```

**Requirements**:
- AWS Account
- Product Advertising Account
- API Keys
- ~$0.20 per 1000 requests

**Data Available**:
- Product name, price, image
- Ratings and reviews
- Availability
- Product details

---

#### eBay API
```python
from ebaysdk.shopping import Connection

# Setup
ebay = Connection(appid='your_ebay_app_id', config_file=None)

# Search products
response = ebay.execute('FindProducts', {
    'QueryKeywords': 'laptop',
    'AvailableItemsOnly': 'true'
})

for product in response.reply.searchResult.item:
    print({
        'title': product.title,
        'price': product.convertedCurrentPrice,
        'image': product.galleryURL,
        'category': product.primaryCategory,
        'item_id': product.itemId
    })
```

**Requirements**:
- eBay Developer Account
- App ID

**Data Available**:
- Products for sale
- Current prices
- Seller ratings
- Shipping info

---

#### Shopify Stores
```python
import shopify

# Setup
shopify.ShopSession.setup(
    api_key='your_api_key',
    secret=os.getenv('SHOPIFY_API_SECRET')
)

# Get products
products = shopify.Product.find()

for product in products:
    print({
        'title': product.title,
        'price': product.variants[0].price,
        'image': product.images[0].src,
        'description': product.body_html,
        'handle': product.handle
    })
```

**Requirements**:
- Access to Shopify store
- API credentials

---

#### JoinedIn/RaphaCMS APIs
```python
import requests

# Search from multiple stores
def fetch_from_multiple_apis():
    sources = {
        'electronics': 'https://api.example1.com/products',
        'fashion': 'https://api.example2.com/items',
        'books': 'https://api.example3.com/products'
    }
    
    all_products = []
    for category, url in sources.items():
        response = requests.get(url, params={
            'category': category,
            'limit': 100
        })
        data = response.json()
        all_products.extend(data['items'])
    
    return all_products
```

---

### 2️⃣ Web Scraping (Advanced - More Data)

#### Using BeautifulSoup
```python
import requests
from bs4 import BeautifulSoup
import time

def scrape_amazon_products(search_query):
    """Scrape Amazon products (educational purposes)"""
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    
    url = f'https://www.amazon.com/s?k={search_query}'
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(response.content, 'html.parser')
        
        products = []
        
        # Find all product containers
        for item in soup.find_all('div', {'data-component-type': 's-search-result'}):
            try:
                title = item.find('h2', class_='s-size-mini').text.strip()
                price_elem = item.find('span', class_='a-price-whole')
                price = price_elem.text.replace('$', '').replace(',', '') if price_elem else 'N/A'
                
                image_elem = item.find('img', class_='s-image')
                image_url = image_elem['src'] if image_elem else 'N/A'
                
                rating_elem = item.find('span', class_='a-icon-star-small')
                rating = rating_elem.text.split()[0] if rating_elem else 'N/A'
                
                products.append({
                    'name': title,
                    'price': float(price) if price != 'N/A' else 0,
                    'image_url': image_url,
                    'rating': float(rating) if rating != 'N/A' else 0,
                    'website': 'Amazon'
                })
                
                # Be respectful to servers
                time.sleep(0.5)
                
            except Exception as e:
                print(f"Error parsing product: {e}")
                continue
        
        return products
        
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        return []

# Usage
products = scrape_amazon_products('laptop')
for product in products[:5]:
    print(product)
```

#### Using Selenium (JavaScript-Heavy Sites)
```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def scrape_with_javascript(url):
    """Scrape sites that load data with JavaScript"""
    
    options = webdriver.ChromeOptions()
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    
    driver = webdriver.Chrome(options=options)
    
    try:
        driver.get(url)
        
        # Wait for content to load
        WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located((By.CLASS_NAME, "product-item"))
        )
        
        products = []
        for item in driver.find_elements(By.CLASS_NAME, "product-item"):
            try:
                title = item.find_element(By.CLASS_NAME, "product-title").text
                price = item.find_element(By.CLASS_NAME, "product-price").text
                image = item.find_element(By.TAG_NAME, "img").get_attribute("src")
                
                products.append({
                    'title': title,
                    'price': price,
                    'image_url': image
                })
            except:
                continue
        
        return products
        
    finally:
        driver.quit()

# Usage
products = scrape_with_javascript('https://example-shop.com/products')
```

#### Using Scrapy (Large-Scale Scraping)
```python
import scrapy
from scrapy.crawler import CrawlerProcess

class ProductSpider(scrapy.Spider):
    name = 'products'
    allowed_domains = ['example.com']
    start_urls = ['https://example.com/products']
    
    def parse(self, response):
        # Extract product data
        for product in response.css('div.product'):
            yield {
                'name': product.css('h2::text').get(),
                'price': product.css('span.price::text').get(),
                'image': product.css('img::attr(src)').get(),
                'url': response.url
            }
        
        # Follow pagination
        next_page = response.css('a.next::attr(href)').get()
        if next_page:
            yield scrapy.Request(
                response.urljoin(next_page),
                callback=self.parse
            )

# Run crawler
process = CrawlerProcess({'USER_AGENT': 'Mozilla/5.0'})
process.crawl(ProductSpider)
process.start()
```

---

### 3️⃣ Free Public APIs (No Auth Needed)

#### Fake Store API (For Testing)
```python
import requests

def fetch_from_fake_store():
    """Free API for testing - good for prototyping"""
    response = requests.get('https://fakestoreapi.com/products')
    products = response.json()
    
    formatted = []
    for product in products:
        formatted.append({
            'name': product['title'],
            'price': product['price'],
            'description': product['description'],
            'category': product['category'],
            'image_url': product['image'],
            'rating': product['rating']['rate'],
            'website': 'FakeStore'
        })
    
    return formatted

# Usage
products = fetch_from_fake_store()
```

#### Open Product Data
```python
import requests

# Product database API
response = requests.get('https://api.opencagedata.com/products')

# Search specific category
response = requests.get(
    'https://api.product-database.org/search',
    params={'query': 'laptop', 'limit': 50}
)
```

---

## 🔌 Integration into Your App

### Step 1: Create Internet Data Service
```python
# backend/services/internet_data_service.py

import requests
from typing import List, Dict
import logging

logger = logging.getLogger(__name__)

class InternetDataService:
    """Fetch real product data from internet sources"""
    
    @staticmethod
    def fetch_from_api(api_url: str, headers: Dict = None) -> List[Dict]:
        """Fetch data from any REST API"""
        try:
            response = requests.get(api_url, headers=headers, timeout=15)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching from API: {e}")
            return []
    
    @staticmethod
    def fetch_fake_store_products() -> List[Dict]:
        """Fetch from FakeStore API (free, no auth needed)"""
        try:
            response = requests.get(
                'https://fakestoreapi.com/products',
                timeout=10
            )
            products = response.json()
            
            formatted = []
            for product in products:
                formatted.append({
                    'google_product_id': f'FAKE_{product["id"]}',
                    'name': product['title'],
                    'description': product['description'],
                    'price': float(product['price']),
                    'category': product['category'],
                    'image_url': product['image'],
                    'rating': float(product['rating']['rate']),
                    'review_count': int(product['rating']['count']),
                    'in_stock': True,
                    'website': 'FakeStore',
                    'website_url': 'https://fakestoreapi.com',
                    'brand': 'Generic'
                })
            
            return formatted
            
        except Exception as e:
            logger.error(f"Error fetching from FakeStore: {e}")
            return []
    
    @staticmethod
    def fetch_multiple_sources() -> List[Dict]:
        """Fetch from multiple internet sources"""
        all_products = []
        
        # Source 1: FakeStore
        fake_store = InternetDataService.fetch_fake_store_products()
        all_products.extend(fake_store)
        logger.info(f"Fetched {len(fake_store)} products from FakeStore")
        
        # Source 2: Another API
        # products = InternetDataService.fetch_from_api('https://another-api.com/products')
        # all_products.extend(products)
        
        return all_products
```

### Step 2: Update Backend Routes
```python
# backend/routes/products.py

from flask import Blueprint, jsonify
from services.internet_data_service import InternetDataService
from models.database import db, Product

products_bp = Blueprint('products', __name__)

@products_bp.route('/init-internet-data', methods=['GET', 'POST'])
def init_internet_data():
    """Initialize database with real internet data"""
    try:
        # Clear existing data
        Product.query.delete()
        db.session.commit()
        
        # Fetch from internet
        internet_service = InternetDataService()
        products_data = internet_service.fetch_multiple_sources()
        
        # Save to database
        for product_data in products_data:
            product = Product(**product_data)
            db.session.add(product)
        
        db.session.commit()
        
        return jsonify({
            'message': 'Internet data initialized successfully',
            'products_created': len(products_data),
            'sources': ['FakeStore', 'Other APIs']
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500
```

### Step 3: Update Environment Variables
```env
# .env

# Data source selection
USE_INTERNET_DATA=True
USE_SAMPLE_DATA=False
USE_GOOGLE_API=False

# API Configuration
FAKE_STORE_API_ENABLED=True
AMAZON_API_ENABLED=False
EBAY_API_ENABLED=False

# Timeouts
API_TIMEOUT=15
SCRAPE_DELAY=1
```

### Step 4: Update Initialization
```python
# backend/app.py

@app.route('/api/init-sample-data', methods=['GET', 'POST'])
def init_sample_data():
    """Initialize with appropriate data source"""
    
    if os.getenv('USE_INTERNET_DATA') == 'True':
        from services.internet_data_service import InternetDataService
        internet_service = InternetDataService()
        products_list = internet_service.fetch_multiple_sources()
        
    elif os.getenv('USE_GOOGLE_API') == 'True':
        from services.google_shopping_service import GoogleShoppingService
        google_service = GoogleShoppingService(api_key, merchant_id)
        products_list = google_service.get_products()
        
    else:
        from services.google_shopping_service import SampleProductGenerator
        generator = SampleProductGenerator()
        products_list = generator.generate_sample_products()
    
    # Save to database
    Product.query.delete()
    for product_data in products_list:
        product = Product(**product_data)
        db.session.add(product)
    
    db.session.commit()
    
    return jsonify({
        'message': 'Data initialized',
        'count': len(products_list)
    }), 201
```

---

## 🚀 How to Use in Your App

### Option 1: Use FakeStore API (Easiest - No Auth)
```bash
# 1. Update .env
USE_INTERNET_DATA=True
FAKE_STORE_API_ENABLED=True

# 2. Restart backend
cd backend
python app.py

# 3. Initialize data from internet
curl http://localhost:5000/api/init-sample-data
```

**Result**: 20 real products from FakeStore API loaded into your database

### Option 2: Scrape Specific Website
```python
# In a new file: backend/services/web_scraper_service.py

from services.internet_data_service import InternetDataService
from bs4 import BeautifulSoup
import requests

class WebScraperService(InternetDataService):
    
    @staticmethod
    def scrape_products(url: str) -> List[Dict]:
        """Generic web scraper for any e-commerce site"""
        try:
            response = requests.get(url, timeout=15)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            products = []
            # Parse based on site structure
            # This varies by website
            
            return products
        except Exception as e:
            logger.error(f"Scraping error: {e}")
            return []
```

### Option 3: Mix Real + Sample Data
```python
# Get 30 products from internet + 70 from sample generator

internet = InternetDataService.fetch_fake_store_products()  # ~30 products
sample = SampleProductGenerator.generate_sample_products(70)

all_products = internet + sample  # 100 total products
```

---

## ⚠️ Important Considerations

### Rate Limiting
```python
import time
from functools import wraps

def rate_limit(calls_per_second=1):
    """Rate limiter decorator"""
    min_interval = 1.0 / calls_per_second
    
    def decorator(func):
        last_called = [0.0]
        
        def wrapper(*args, **kwargs):
            elapsed = time.time() - last_called[0]
            left_to_wait = min_interval - elapsed
            
            if left_to_wait > 0:
                time.sleep(left_to_wait)
            
            ret = func(*args, **kwargs)
            last_called[0] = time.time()
            return ret
        
        return wrapper
    return decorator

@rate_limit(calls_per_second=2)  # 2 requests per second max
def fetch_data(url):
    return requests.get(url)
```

### Error Handling
```python
import requests
from requests.adapters import HTTPAdapter
from requests.packages.urllib3.util.retry import Retry

def get_session_with_retries():
    """Session with automatic retries"""
    session = requests.Session()
    
    retry = Retry(
        total=3,
        read=3,
        connect=3,
        backoff_factor=0.5,
        status_forcelist=(500, 502, 504)
    )
    
    adapter = HTTPAdapter(max_retries=retry)
    session.mount('http://', adapter)
    session.mount('https://', adapter)
    
    return session

# Usage
session = get_session_with_retries()
response = session.get('https://fakestoreapi.com/products')
```

### User-Agent Headers
```python
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

response = requests.get(url, headers=headers)
```

### Respect Robots.txt & Terms of Service
```
Before scraping any site:
1. Check robots.txt (https://example.com/robots.txt)
2. Read Terms of Service
3. Use official API if available
4. Respect rate limits
5. Identify yourself (User-Agent)
```

---

## 📋 Requirements.txt Updates

```txt
# Add these for internet data fetching
requests>=2.31.0
beautifulsoup4>=4.12.0
lxml>=4.9.0
selenium>=4.0.0  # For JavaScript-heavy sites
scrapy>=2.8.0    # For large-scale scraping
amazon-api>=0.2.15  # For Amazon API
ebaysdk>=2.1.5   # For eBay API
python-dotenv>=1.0.0
```

Install:
```bash
pip install requests beautifulsoup4 lxml
```

---

## 🎯 Recommended Approach

### For Quick Start (Easiest)
```
✅ Use FakeStore API
- No authentication
- Free
- Good for testing
- ~20 products
- Fast integration time
```

### For More Data (Medium)
```
✅ Web Scraping (BeautifulSoup)
- More products available
- No auth needed
- Requires HTML knowledge
- Must respect rate limits
- ~100-1000 products possible
```

### For Real Commerce Data (Best)
```
✅ Official APIs (Amazon, eBay, Shopify)
- Real product data
- Official & legal
- May require payment
- Good rate limits
- Production-ready
```

---

## 🔄 Quick Setup to Fetch from Internet

### 1. Install Required Package
```bash
pip install requests
```

### 2. Create Service File
```python
# backend/services/internet_data_service.py
# Copy code from "Integration into Your App" section above
```

### 3. Update .env
```env
USE_INTERNET_DATA=True
USE_SAMPLE_DATA=False
```

### 4. Restart Backend
```bash
cd backend
python app.py
```

### 5. Initialize Data
```bash
curl http://localhost:5000/api/init-sample-data
```

### ✅ Done! Now you have real data from the internet

---

## 📊 Data From Different Sources

| Source | Data Quality | Speed | Auth | Cost | Products |
|--------|------------|-------|------|------|----------|
| FakeStore | Good | Fast | ✗ | Free | 20 |
| Web Scraping | Medium | Slow | ✗ | Free | 100-1000 |
| Amazon API | Excellent | Medium | ✓ | $$$$ | Unlimited |
| eBay API | Excellent | Medium | ✓ | $$ | Unlimited |
| Shopify Stores | Excellent | Fast | ✓ | Free-$ | Varies |
| Google Shopping | Excellent | Medium | ✓ | $ | Unlimited |

---

## 🚨 Legal & Ethical Guidelines

✅ **Do This**:
- Use official APIs
- Respect rate limits
- Identify yourself
- Cache results
- Follow robots.txt

❌ **Don't Do This**:
- Ignore Terms of Service
- Hammer with rapid requests
- Scrape without permission
- Redistribute copyrighted content
- Hide your scraper identity

---

## 📞 Summary

**Yes! You can fetch real data from the internet:**

1. **Easiest**: Use FakeStore API (free, no auth)
2. **Best**: Use official e-commerce APIs
3. **Most Data**: Use web scraping (BeautifulSoup)

**To enable right now**:
```bash
Set USE_INTERNET_DATA=True in .env
pip install requests
Restart backend
Visit /api/init-sample-data
```

**Your system will load real products instead of sample data!** 🌐
