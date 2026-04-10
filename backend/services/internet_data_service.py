"""
Internet Data Service - Fetch real products from internet sources
"""

import requests
import logging
from typing import List, Dict, Optional
from datetime import datetime
import time

logger = logging.getLogger(__name__)

class InternetDataService:
    """Service for fetching real product data from internet sources"""
    
    @staticmethod
    def fetch_from_api(
        api_url: str,
        headers: Optional[Dict] = None,
        timeout: int = 15
    ) -> Dict:
        """
        Fetch data from any REST API
        
        Args:
            api_url: Full URL to API endpoint
            headers: Optional custom headers
            timeout: Request timeout in seconds
            
        Returns:
            Parsed JSON response or empty dict on error
        """
        try:
            default_headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            
            if headers:
                default_headers.update(headers)
            
            response = requests.get(api_url, headers=default_headers, timeout=timeout)
            response.raise_for_status()
            
            logger.info(f"Successfully fetched data from {api_url}")
            return response.json()
            
        except requests.exceptions.Timeout:
            logger.error(f"Timeout fetching from {api_url}")
            return {}
        except requests.exceptions.ConnectionError:
            logger.error(f"Connection error fetching from {api_url}")
            return {}
        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching from API {api_url}: {e}")
            return {}
        except ValueError as e:
            logger.error(f"Invalid JSON response from {api_url}: {e}")
            return {}
    
    @staticmethod
    def fetch_fake_store_products() -> List[Dict]:
        """
        Fetch products from FakeStore API
        
        Free API with ~20 sample products
        Perfect for testing and demos
        
        Returns:
            List of formatted product dictionaries
        """
        try:
            logger.info("Fetching products from FakeStore API...")
            
            # FakeStore Electronics
            response = requests.get(
                'https://fakestoreapi.com/products/category/electronics',
                timeout=10
            )
            response.raise_for_status()
            electronics = response.json()
            
            # FakeStore Jewelery
            response = requests.get(
                'https://fakestoreapi.com/products/category/jewelery',
                timeout=10
            )
            response.raise_for_status()
            jewelery = response.json()
            
            # FakeStore Men's Clothing
            response = requests.get(
                'https://fakestoreapi.com/products/category/men\'s clothing',
                timeout=10
            )
            response.raise_for_status()
            mens = response.json()
            
            # Combine all
            all_products = electronics + jewelery + mens
            
            formatted = []
            for idx, product in enumerate(all_products, 1):
                formatted.append({
                    'google_product_id': f'FAKESTORE_{product["id"]}_{idx}',
                    'name': product['title'],
                    'description': product['description'],
                    'price': float(product['price']),
                    'category': product['category'].title(),
                    'image_url': product['image'],
                    'rating': float(product['rating']['rate']),
                    'review_count': int(product['rating']['count']),
                    'in_stock': True,
                    'website': 'FakeStore',
                    'website_url': 'https://fakestoreapi.com',
                    'brand': 'Generic Brand',
                    'currency': 'USD'
                })
            
            logger.info(f"Successfully fetched {len(formatted)} products from FakeStore")
            return formatted
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching from FakeStore: {e}")
            return []
        except (KeyError, ValueError) as e:
            logger.error(f"Error parsing FakeStore data: {e}")
            return []
    
    @staticmethod
    def fetch_open_library_books() -> List[Dict]:
        """
        Fetch books from Open Library API
        
        Free API with millions of books
        
        Returns:
            List of formatted book dictionaries
        """
        try:
            logger.info("Fetching books from Open Library API...")
            
            # Search for programming books
            response = requests.get(
                'https://openlibrary.org/search.json',
                params={
                    'q': 'programming',
                    'limit': 20
                },
                timeout=10
            )
            response.raise_for_status()
            data = response.json()
            
            formatted = []
            for idx, book in enumerate(data.get('docs', [])[:20], 1):
                # Skip books without covers
                if not book.get('cover_i'):
                    continue
                
                formatted.append({
                    'google_product_id': f'OPENLIBRARY_{book.get("key", idx)}',
                    'name': book.get('title', 'Unknown Title'),
                    'description': f'Author: {", ".join(book.get("author_name", ["Unknown"])[:1])}',
                    'price': round(10 + (idx % 30), 2),  # Synthetic price
                    'category': 'Books',
                    'image_url': f'https://covers.openlibrary.org/b/id/{book.get("cover_i")}-M.jpg',
                    'rating': 4.0 + (idx % 10) / 10,  # Synthetic rating
                    'review_count': idx * 10,
                    'in_stock': True,
                    'website': 'OpenLibrary',
                    'website_url': f'https://openlibrary.org{book.get("key", "")}',
                    'brand': book.get('author_name', ['Unknown'])[0],
                    'currency': 'USD'
                })
            
            logger.info(f"Successfully fetched {len(formatted)} books from Open Library")
            return formatted
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching from Open Library: {e}")
            return []
        except (KeyError, ValueError) as e:
            logger.error(f"Error parsing Open Library data: {e}")
            return []
    
    @staticmethod
    def fetch_pokemon_api() -> List[Dict]:
        """
        Fetch Pokemon products (toys/collectibles)
        
        Free PokeAPI
        
        Returns:
            List of formatted product dictionaries
        """
        try:
            logger.info("Fetching Pokemon products from API...")
            
            response = requests.get(
                'https://pokeapi.co/api/v2/pokemon',
                params={'limit': 30},
                timeout=10
            )
            response.raise_for_status()
            data = response.json()
            
            formatted = []
            for idx, pokemon in enumerate(data.get('results', [])[:20], 1):
                pokemon_detail = requests.get(pokemon['url'], timeout=5).json()
                
                formatted.append({
                    'google_product_id': f'POKEMON_{pokemon_detail["id"]}',
                    'name': f'Pokemon {pokemon["name"].title()} Figure',
                    'description': f'Official Pokemon collectible figure - {pokemon["name"].title()}',
                    'price': round(15.99 + (idx % 20), 2),
                    'category': 'Toys',
                    'image_url': pokemon_detail['sprites']['front_default'],
                    'rating': 4.0 + (idx % 10) / 10,
                    'review_count': idx * 15,
                    'in_stock': True,
                    'website': 'PokeShop',
                    'website_url': 'https://pokeapi.co/api/v2/pokemon',
                    'brand': 'Pokemon Official',
                    'currency': 'USD'
                })
                
                time.sleep(0.1)  # Be respectful to API
            
            logger.info(f"Successfully fetched {len(formatted)} Pokemon products")
            return formatted
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching from PokeAPI: {e}")
            return []
        except (KeyError, ValueError) as e:
            logger.error(f"Error parsing PokeAPI data: {e}")
            return []
    
    @staticmethod
    def fetch_multiple_sources() -> List[Dict]:
        """
        Fetch from multiple internet sources
        Combines 3 different free APIs for variety
        
        Returns:
            List of all products from all sources
        """
        all_products = []
        
        logger.info("Starting multi-source data fetch...")
        
        # Source 1: FakeStore API
        logger.info("Fetching from source 1: FakeStore API")
        fake_store = InternetDataService.fetch_fake_store_products()
        all_products.extend(fake_store)
        logger.info(f"Added {len(fake_store)} products from FakeStore")
        
        # Source 2: Open Library Books
        logger.info("Fetching from source 2: Open Library")
        books = InternetDataService.fetch_open_library_books()
        all_products.extend(books)
        logger.info(f"Added {len(books)} books from Open Library")
        
        # Source 3: Pokemon (Toys)
        logger.info("Fetching from source 3: Pokemon API")
        pokemon = InternetDataService.fetch_pokemon_api()
        all_products.extend(pokemon)
        logger.info(f"Added {len(pokemon)} Pokemon products")
        
        logger.info(f"Total products fetched from internet: {len(all_products)}")
        return all_products
    
    @staticmethod
    def fetch_with_fallback(primary_source: str = 'internet', 
                           fallback_source: str = 'sample') -> List[Dict]:
        """
        Fetch with fallback to sample data if internet fails
        
        Args:
            primary_source: 'internet' or 'sample'
            fallback_source: Fallback if primary fails
            
        Returns:
            List of products from whichever source succeeds
        """
        if primary_source == 'internet':
            products = InternetDataService.fetch_multiple_sources()
            
            if products:
                logger.info(f"Successfully fetched {len(products)} from internet")
                return products
            else:
                logger.warning("Internet fetch failed, falling back to sample data")
                
                if fallback_source == 'sample':
                    from google_shopping_service import SampleProductGenerator
                    return SampleProductGenerator.generate_sample_products()
        
        return []


# Example usage
if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    
    # Test fetch from internet
    service = InternetDataService()
    
    print("\n=== Fetching from FakeStore only ===")
    products = service.fetch_fake_store_products()
    print(f"Got {len(products)} products")
    if products:
        print(f"Example: {products[0]}\n")
    
    print("\n=== Fetching from Books ===")
    books = service.fetch_open_library_books()
    print(f"Got {len(books)} books")
    if books:
        print(f"Example: {books[0]}\n")
    
    print("\n=== Fetching from All Sources ===")
    all_products = service.fetch_multiple_sources()
    print(f"Total products from internet: {len(all_products)}")
    
    if all_products:
        print("\nSample products:")
        for i, product in enumerate(all_products[:3], 1):
            print(f"\n{i}. {product['name']}")
            print(f"   Price: ${product['price']}")
            print(f"   Website: {product['website']}")
            print(f"   Rating: {product['rating']} stars")
