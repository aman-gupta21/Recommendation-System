from flask import Blueprint, request, jsonify
from models.database import db, User, Product, Purchase, ProductView, Rating, Recommendation
from algorithms.recommender import HybridRecommender
from datetime import datetime
import pandas as pd
import numpy as np
import os
import jwt

recommendations_bp = Blueprint('recommendations', __name__, url_prefix='/api/recommendations')

def get_user_id_from_token():
    """Extract user ID from JWT token"""
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    if not token:
        return None
    
    try:
        data = jwt.decode(token, os.environ.get('JWT_SECRET', 'dev-secret'), algorithms=['HS256'])
        return data['user_id']
    except:
        return None

@recommendations_bp.route('/for-user', methods=['GET'])
def get_recommendations_for_user():
    """Get personalized recommendations for the current user"""
    try:
        user_id = get_user_id_from_token()
        if not user_id:
            return jsonify({'message': 'Unauthorized'}), 401
        
        user = User.query.get(user_id)
        if not user:
            return jsonify({'message': 'User not found'}), 404
        
        n_recommendations = request.args.get('count', 10, type=int)
        
        # Get cached recommendations first
        cached_recs = Recommendation.query.filter_by(user_id=user_id).limit(n_recommendations).all()
        
        if cached_recs and len(cached_recs) >= n_recommendations:
            return jsonify({
                'user_id': user_id,
                'recommendations': [
                    {
                        'product_id': rec.product_id,
                        'product': rec.product.to_dict(),
                        'score': rec.score,
                        'reason': rec.reason
                    } for rec in cached_recs
                ]
            }), 200
        
        # Generate new recommendations
        products = Product.query.all()
        if not products:
            return jsonify({'message': 'No products available'}), 404
        
        # Build user-product interaction matrix
        purchases = Purchase.query.filter_by(user_id=user_id).all()
        ratings = Rating.query.filter_by(user_id=user_id).all()
        views = ProductView.query.filter_by(user_id=user_id).all()
        
        user_history = {}
        for purchase in purchases:
            user_history[purchase.product_id] = 2.0  # High weight for purchases
        for rating in ratings:
            user_history[rating.product_id] = rating.rating / 5.0
        for view in views:
            if view.product_id not in user_history:
                user_history[view.product_id] = 0.5
        
        if not user_history:
            # No interaction history, return random products
            random_products = np.random.choice(products, min(n_recommendations, len(products)), replace=False)
            return jsonify({
                'user_id': user_id,
                'recommendations': [
                    {
                        'product_id': p.id,
                        'product': p.to_dict(),
                        'score': 0.5,
                        'reason': 'New user recommendation'
                    } for p in random_products
                ]
            }), 200
        
        # Build feature matrix
        product_features = HybridRecommender.extract_features_from_products([p.to_dict() for p in products])
        
        # Get hybrid recommendations
        recommender = HybridRecommender()
        recommendations = recommender.get_hybrid_recommendations(
            user_id=user_id,
            user_product_matrix=pd.DataFrame(),  # Placeholder, not used in this simplified version
            product_features=product_features,
            user_product_history=user_history,
            n_recommendations=n_recommendations
        )
        
        # Filter out already purchased/rated products
        recommendations = [r for r in recommendations if r[0] not in user_history][:n_recommendations]
        
        # Cache recommendations
        for product_id, score, reason in recommendations:
            existing_rec = Recommendation.query.filter_by(user_id=user_id, product_id=product_id).first()
            if existing_rec:
                existing_rec.score = score
                existing_rec.reason = reason
                existing_rec.generated_at = datetime.utcnow()
            else:
                rec = Recommendation(user_id=user_id, product_id=product_id, score=score, reason=reason)
                db.session.add(rec)
        
        db.session.commit()
        
        return jsonify({
            'user_id': user_id,
            'recommendations': [
                {
                    'product_id': product_id,
                    'product': Product.query.get(product_id).to_dict(),
                    'score': score,
                    'reason': reason
                } for product_id, score, reason in recommendations
            ]
        }), 200
    
    except Exception as e:
        return jsonify({'message': 'Error getting recommendations', 'error': str(e)}), 500

@recommendations_bp.route('/trending', methods=['GET'])
def get_trending_products():
    """Get trending products based on views and purchases"""
    try:
        n_products = request.args.get('count', 10, type=int)
        time_period = request.args.get('period', '7')  # days
        
        # Get trending by view count
        trending = Product.query.outerjoin(ProductView).group_by(Product.id).order_by(
            db.desc(db.func.count(ProductView.id))
        ).limit(n_products).all()
        
        return jsonify({
            'trending_products': [p.to_dict() for p in trending]
        }), 200
    
    except Exception as e:
        return jsonify({'message': 'Error fetching trending products', 'error': str(e)}), 500

@recommendations_bp.route('/similar/<int:product_id>', methods=['GET'])
def get_similar_products_detailed(product_id):
    """Get detailed similar product recommendations"""
    try:
        product = Product.query.get(product_id)
        if not product:
            return jsonify({'message': 'Product not found'}), 404
        
        # Get similar products by category
        similar_category = Product.query.filter(
            Product.id != product_id,
            Product.category == product.category
        ).limit(5).all()
        
        # Get similar by brand
        similar_brand = Product.query.filter(
            Product.id != product_id,
            Product.brand == product.brand
        ).limit(5).all()
        
        # Combine and deduplicate
        all_similar = {p.id: p for p in similar_category + similar_brand}
        
        return jsonify({
            'source_product': product.to_dict(),
            'similar_products': [p.to_dict() for p in list(all_similar.values())[:10]]
        }), 200
    
    except Exception as e:
        return jsonify({'message': 'Error getting similar products', 'error': str(e)}), 500

@recommendations_bp.route('/track-view', methods=['POST'])
def track_product_view():
    """Track when a user views a product"""
    try:
        user_id = get_user_id_from_token()
        data = request.get_json()
        product_id = data.get('product_id')
        time_spent = data.get('time_spent', 0)
        
        if not product_id:
            return jsonify({'message': 'Product ID required'}), 400
        
        product = Product.query.get(product_id)
        if not product:
            return jsonify({'message': 'Product not found'}), 404
        
        if user_id:
            view = ProductView(user_id=user_id, product_id=product_id, time_spent=time_spent)
            db.session.add(view)
            db.session.commit()
        
        return jsonify({'message': 'View tracked successfully'}), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': 'Error tracking view', 'error': str(e)}), 500
