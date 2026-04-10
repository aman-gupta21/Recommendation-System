from flask import Blueprint, request, jsonify
from models.database import db, Product, Purchase, Rating, ProductView, Recommendation
from algorithms.recommender import HybridRecommender
from datetime import datetime
import pandas as pd
from sqlalchemy import func
import os

products_bp = Blueprint('products', __name__, url_prefix='/api/products')

@products_bp.route('/search', methods=['GET'])
def search_products():
    """Search products and compare prices across all websites"""
    try:
        query = request.args.get('q', '').strip()
        
        if not query or len(query) < 2:
            return jsonify({'message': 'Search query must be at least 2 characters', 'results': []}), 200
        
        # Search products by name, category, or brand
        products = Product.query.filter(
            (Product.name.ilike(f'%{query}%')) |
            (Product.category.ilike(f'%{query}%')) |
            (Product.brand.ilike(f'%{query}%'))
        ).all()
        
        # Group products by name and collect from different websites
        grouped = {}
        for product in products:
            # Use a normalized product name as key
            product_key = product.name.lower()
            
            if product_key not in grouped:
                grouped[product_key] = {
                    'name': product.name,
                    'category': product.category,
                    'brand': product.brand,
                    'image_url': product.image_url,
                    'description': product.description,
                    'rating': product.rating,
                    'review_count': product.review_count,
                    'offers': []
                }
            
            # Add website offer
            grouped[product_key]['offers'].append({
                'id': product.id,
                'website': product.website,
                'price': product.price,
                'currency': product.currency,
                'in_stock': product.in_stock,
                'website_url': product.website_url,
                'product_url': product.product_url
            })
        
        # Sort offers by price
        for product in grouped.values():
            product['offers'] = sorted(product['offers'], key=lambda x: x['price'])
            product['min_price'] = product['offers'][0]['price'] if product['offers'] else 0
            product['max_price'] = product['offers'][-1]['price'] if product['offers'] else 0
        
        # Convert to list and sort by relevance (number of offers)
        results = list(grouped.values())
        results = sorted(results, key=lambda x: len(x['offers']), reverse=True)
        
        return jsonify({
            'query': query,
            'count': len(results),
            'results': results
        }), 200
    
    except Exception as e:
        return jsonify({'message': 'Error searching products', 'error': str(e)}), 500

@products_bp.route('', methods=['GET'])
def get_products():
    """Get all products with optional filtering and pagination"""
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 20, type=int)
        category = request.args.get('category')
        brand = request.args.get('brand')
        min_price = request.args.get('min_price', type=float)
        max_price = request.args.get('max_price', type=float)
        search = request.args.get('search')
        
        query = Product.query
        
        if category:
            query = query.filter_by(category=category)
        if brand:
            query = query.filter_by(brand=brand)
        if min_price is not None:
            query = query.filter(Product.price >= min_price)
        if max_price is not None:
            query = query.filter(Product.price <= max_price)
        if search:
            query = query.filter(Product.name.ilike(f'%{search}%'))
        
        pagination = query.paginate(page=page, per_page=per_page)
        
        return jsonify({
            'products': [p.to_dict() for p in pagination.items],
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page,
            'per_page': per_page
        }), 200
    
    except Exception as e:
        return jsonify({'message': 'Error fetching products', 'error': str(e)}), 500

@products_bp.route('/<int:product_id>', methods=['GET'])
def get_product(product_id):
    """Get a single product"""
    try:
        product = Product.query.get(product_id)
        
        if not product:
            return jsonify({'message': 'Product not found'}), 404
        
        product_dict = product.to_dict()
        product_dict['rating_count'] = product.ratings.count()
        product_dict['purchase_count'] = product.purchases.count()
        
        return jsonify(product_dict), 200
    
    except Exception as e:
        return jsonify({'message': 'Error fetching product', 'error': str(e)}), 500

@products_bp.route('/<int:product_id>/similar', methods=['GET'])
def get_similar_products(product_id):
    """Get similar products based on category and features"""
    try:
        product = Product.query.get(product_id)
        
        if not product:
            return jsonify({'message': 'Product not found'}), 404
        
        # Get similar products by category and brand
        similar = Product.query.filter(
            Product.id != product_id,
            (Product.category == product.category) | (Product.brand == product.brand)
        ).limit(10).all()
        
        return jsonify({
            'product_id': product_id,
            'similar_products': [p.to_dict() for p in similar]
        }), 200
    
    except Exception as e:
        return jsonify({'message': 'Error fetching similar products', 'error': str(e)}), 500

@products_bp.route('/categories', methods=['GET'])
def get_categories():
    """Get all product categories"""
    try:
        categories = db.session.query(Product.category).distinct().all()
        category_list = [cat[0] for cat in categories if cat[0]]
        
        return jsonify({
            'categories': sorted(category_list),
            'count': len(category_list)
        }), 200
    
    except Exception as e:
        return jsonify({'message': 'Error fetching categories', 'error': str(e)}), 500

@products_bp.route('/brands', methods=['GET'])
def get_brands():
    """Get all product brands"""
    try:
        brands = db.session.query(Product.brand).distinct().all()
        brand_list = [brand[0] for brand in brands if brand[0]]
        
        return jsonify({
            'brands': sorted(brand_list),
            'count': len(brand_list)
        }), 200
    
    except Exception as e:
        return jsonify({'message': 'Error fetching brands', 'error': str(e)}), 500

@products_bp.route('/<int:product_id>/rate', methods=['POST'])
def rate_product(product_id):
    """Rate a product"""
    try:
        from routes.auth import token_required
        from functools import wraps
        import jwt
        
        # Get user from token
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        if not token:
            return jsonify({'message': 'Unauthorized'}), 401
        
        try:
            data = jwt.decode(token, os.environ.get('JWT_SECRET', 'dev-secret'), algorithms=['HS256'])
            user_id = data['user_id']
        except:
            return jsonify({'message': 'Invalid token'}), 401
        
        data = request.get_json()
        
        product = Product.query.get(product_id)
        if not product:
            return jsonify({'message': 'Product not found'}), 404
        
        rating_value = data.get('rating', 0)
        review = data.get('review', '')
        
        if rating_value < 1 or rating_value > 5:
            return jsonify({'message': 'Rating must be between 1 and 5'}), 400
        
        existing_rating = Rating.query.filter_by(user_id=user_id, product_id=product_id).first()
        
        if existing_rating:
            existing_rating.rating = rating_value
            existing_rating.review = review
            existing_rating.updated_at = datetime.utcnow()
        else:
            rating = Rating(user_id=user_id, product_id=product_id, rating=rating_value, review=review)
            db.session.add(rating)
        
        db.session.commit()
        
        return jsonify({'message': 'Product rated successfully'}), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': 'Error rating product', 'error': str(e)}), 500
