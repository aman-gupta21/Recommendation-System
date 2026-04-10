import requests
from typing import List, Dict, Optional
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

class GoogleShoppingService:
    """Service for fetching products from Google Shopping API"""
    
    def __init__(self, api_key: str, merchant_id: str):
        self.api_key = api_key
        self.merchant_id = merchant_id
        self.base_url = "https://www.googleapis.com/content/v2.1"
    
    def get_products(self, 
                    max_results: int = 100,
                    page_token: Optional[str] = None) -> Dict:
        """
        Fetch products from Google Merchant Center
        """
        try:
            url = f"{self.base_url}/{self.merchant_id}/products"
            
            params = {
                'key': self.api_key,
                'maxResults': max_results,
            }
            
            if page_token:
                params['pageToken'] = page_token
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            return response.json()
        
        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching products from Google Shopping: {e}")
            return {'resources': []}
    
    def search_products(self, 
                       query: str,
                       max_results: int = 50) -> List[Dict]:
        """
        Search for products using Google Shopping API
        This uses the Product API to search
        """
        try:
            # Note: This is a simplified implementation
            # In production, you'd use the Google Shopping Search API
            
            # For now, we'll return a structure that can be populated
            # with actual Google Shopping data
            
            logger.info(f"Searching for products: {query}")
            
            return []
        
        except Exception as e:
            logger.error(f"Error searching products: {e}")
            return []
    
    @staticmethod
    def transform_google_product(google_product: Dict) -> Dict:
        """
        Transform Google Shopping API product to our internal format
        """
        return {
            'google_product_id': google_product.get('id', ''),
            'name': google_product.get('title', ''),
            'description': google_product.get('description', ''),
            'price': float(google_product.get('price', {}).get('value', 0)),
            'currency': google_product.get('price', {}).get('currency', 'USD'),
            'category': google_product.get('productTypes', [''])[0] if google_product.get('productTypes') else '',
            'brand': google_product.get('brand', ''),
            'image_url': google_product.get('imageLink', ''),
            'product_url': google_product.get('link', ''),
            'in_stock': google_product.get('availability', 'out of stock').lower() == 'in stock',
            'rating': float(google_product.get('rating', 0)),
            'review_count': int(google_product.get('reviewCount', 0)),
        }
    
    def fetch_and_sync_products(self, db, Product):
        """
        Fetch products from Google Shopping API and sync to database
        """
        try:
            page_token = None
            total_synced = 0
            
            while True:
                result = self.get_products(max_results=100, page_token=page_token)
                
                if not result.get('resources'):
                    break
                
                for google_product in result['resources']:
                    product_data = self.transform_google_product(google_product)
                    
                    # Check if product already exists
                    existing_product = Product.query.filter_by(
                        google_product_id=product_data['google_product_id']
                    ).first()
                    
                    if existing_product:
                        # Update existing product
                        for key, value in product_data.items():
                            setattr(existing_product, key, value)
                    else:
                        # Create new product
                        new_product = Product(**product_data)
                        db.session.add(new_product)
                    
                    total_synced += 1
                
                # Check for next page
                page_token = result.get('nextPageToken')
                if not page_token:
                    break
            
            db.session.commit()
            logger.info(f"Successfully synced {total_synced} products from Google Shopping")
            return total_synced
        
        except Exception as e:
            logger.error(f"Error syncing products: {e}")
            db.session.rollback()
            return 0


# Sample data generator for testing without actual Google API
class SampleProductGenerator:
    """Generate sample e-commerce products for testing"""
    
    @staticmethod
    def _get_image_url_for_category(category: str, product_id: int) -> str:
        """Get a realistic product image URL based on category"""
        image_mapping = {
            'Electronics': 'electronics,gadget,camera',
            'Clothing': 'fashion,clothing,apparel',
            'Home & Garden': 'furniture,home,interior',
            'Books': 'book,literature,knowledge',
            'Sports': 'sports,equipment,fitness',
            'Toys': 'toy,game,child',
            'Beauty': 'beauty,cosmetics,makeup'
        }
        
        search_term = image_mapping.get(category, 'product')
        # Use picsum.photos which offers high-quality placeholder images
        return f'https://picsum.photos/300/300?random={product_id}&q={search_term}'

    @staticmethod
    def _get_website_and_url(product_id: int, product_name: str):
        """Get website source and generate website-specific URL"""
        websites = ['Amazon', 'Flipkart', 'eBay', 'Walmart', 'AliExpress', 'Best Buy', 'Target']
        website = websites[product_id % len(websites)]
        
        # Generate website-specific URLs
        product_slug = product_name.lower().replace(' ', '-')
        
        url_mapping = {
            'Amazon': f'https://www.amazon.com/s?k={product_name.replace(" ", "+")}',
            'Flipkart': f'https://www.flipkart.com/search?q={product_name.replace(" ", "%20")}',
            'eBay': f'https://www.ebay.com/sch/i.html?_nkw={product_name.replace(" ", "+")}',
            'Walmart': f'https://www.walmart.com/search?q={product_name.replace(" ", "%20")}',
            'AliExpress': f'https://www.aliexpress.com/wholesale?SearchText={product_name.replace(" ", "+")}',
            'Best Buy': f'https://www.bestbuy.com/site/searchpage.jsp?st={product_name.replace(" ", "+")}',
            'Target': f'https://www.target.com/s?searchTerm={product_name.replace(" ", "+")}',
        }
        
        return website, url_mapping.get(website, f'https://example.com/search?q={product_name.replace(" ", "+")}')

    @staticmethod
    def generate_sample_products(count: int = 100) -> List[Dict]:
        """Generate sample products from multiple websites with same product on different sites"""
        
        categories = [
            'Electronics', 'Clothing', 'Home & Garden',
            'Books', 'Sports', 'Toys', 'Beauty'
        ]
        
        brands = [
            'TechBrand', 'StyleCo', 'HomeMax',
            'BookPro', 'SportZone', 'ToyWorld', 'BeautyPlus'
        ]
        
        websites = ['Amazon', 'Flipkart', 'eBay', 'Walmart', 'AliExpress', 'Best Buy', 'Target']
        
        # Create unique products first (about 15-20 per category)
        unique_products = []
        product_counter = 0
        
        for category_idx, category in enumerate(categories):
            for brand_idx, brand in enumerate(brands):
                product_name = f'{brand} {category}'
                base_price = round(20 + (product_counter % 50) * 10 + (product_counter // 50) * 5, 2)
                
                unique_products.append({
                    'base_id': product_counter,
                    'name': product_name,
                    'description': f'High-quality {category.lower()} product from {brand}. Perfect for customers looking for reliable products.',
                    'base_price': base_price,
                    'category': category,
                    'brand': brand,
                    'rating': round(3.5 + (product_counter % 20) / 10, 1),
                    'review_count': (product_counter % 100) * 5,
                    'image_id': product_counter
                })
                product_counter += 1
        
        # Now create the same product on multiple websites with different prices
        sample_products = []
        product_id = 1
        
        for i, unique_product in enumerate(unique_products):
            # For each unique product, create it on 4-5 different websites with price variation
            num_websites = 4 + (i % 2)  # 4-5 websites per product
            selected_websites = [websites[(i + j) % len(websites)] for j in range(num_websites)]
            selected_websites = list(dict.fromkeys(selected_websites))  # Remove duplicates
            
            for website_idx, website in enumerate(selected_websites):
                # Create price variation per website (±15%)
                price_variation = round(unique_product['base_price'] * (0.85 + (website_idx % 3) * 0.1), 2)
                
                # Generate website-specific URL
                product_slug = unique_product['name'].lower().replace(' ', '-')
                url_mapping = {
                    'Amazon': f'https://www.amazon.com/s?k={unique_product["name"].replace(" ", "+")}',
                    'Flipkart': f'https://www.flipkart.com/search?q={unique_product["name"].replace(" ", "%20")}',
                    'eBay': f'https://www.ebay.com/sch/i.html?_nkw={unique_product["name"].replace(" ", "+")}',
                    'Walmart': f'https://www.walmart.com/search?q={unique_product["name"].replace(" ", "%20")}',
                    'AliExpress': f'https://www.aliexpress.com/wholesale?SearchText={unique_product["name"].replace(" ", "+")}',
                    'Best Buy': f'https://www.bestbuy.com/site/searchpage.jsp?st={unique_product["name"].replace(" ", "+")}',
                    'Target': f'https://www.target.com/s?searchTerm={unique_product["name"].replace(" ", "+")}',
                }
                
                product = {
                    'google_product_id': f'PROD_{product_id:06d}_{website}',
                    'name': unique_product['name'],
                    'description': unique_product['description'],
                    'price': price_variation,
                    'currency': 'USD',
                    'category': unique_product['category'],
                    'brand': unique_product['brand'],
                    'image_url': SampleProductGenerator._get_image_url_for_category(unique_product['category'], unique_product['image_id']),
                    'product_url': f'https://example.com/products/{product_id}',
                    'website': website,
                    'website_url': url_mapping.get(website, f'https://example.com/search?q={unique_product["name"].replace(" ", "+")}'),
                    'in_stock': (product_id + website_idx) % 10 != 0,  # 90% in stock
                    'rating': unique_product['rating'],
                    'review_count': unique_product['review_count'],
                }
                
                sample_products.append(product)
                product_id += 1
                
                # Stop if we have enough products
                if len(sample_products) >= count:
                    return sample_products
        
        return sample_products
