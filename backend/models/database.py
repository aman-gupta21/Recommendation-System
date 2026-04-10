from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class User(db.Model):
    """User model for storing customer information"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(255))
    first_name = db.Column(db.String(120))
    last_name = db.Column(db.String(120))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_active = db.Column(db.Boolean, default=True)
    
    # Relationships
    purchases = db.relationship('Purchase', backref='user', lazy='dynamic')
    ratings = db.relationship('Rating', backref='user', lazy='dynamic')
    views = db.relationship('ProductView', backref='user', lazy='dynamic')
    
    def to_dict(self):
        return {
            'id': self.id,
            'email': self.email,
            'username': self.username,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'created_at': self.created_at.isoformat(),
        }

class Product(db.Model):
    """Product model for storing e-commerce products"""
    __tablename__ = 'products'
    
    id = db.Column(db.Integer, primary_key=True)
    google_product_id = db.Column(db.String(255), unique=True, index=True)
    name = db.Column(db.String(500), nullable=False, index=True)
    description = db.Column(db.Text)
    price = db.Column(db.Float, nullable=False)
    currency = db.Column(db.String(10), default='USD')
    category = db.Column(db.String(255), index=True)
    brand = db.Column(db.String(255), index=True)
    image_url = db.Column(db.String(500))
    product_url = db.Column(db.String(500))
    website = db.Column(db.String(100), default='Amazon', index=True)  # NEW: Website source
    website_url = db.Column(db.String(500))  # NEW: Direct link to product on website
    in_stock = db.Column(db.Boolean, default=True)
    rating = db.Column(db.Float, default=0.0)
    review_count = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Vector representation for content-based filtering (store as JSON)
    features = db.Column(db.Text)  # JSON string of product features
    
    # Relationships
    purchases = db.relationship('Purchase', backref='product', lazy='dynamic')
    ratings = db.relationship('Rating', backref='product', lazy='dynamic')
    views = db.relationship('ProductView', backref='product', lazy='dynamic')
    
    def to_dict(self):
        return {
            'id': self.id,
            'google_product_id': self.google_product_id,
            'name': self.name,
            'description': self.description,
            'price': self.price,
            'currency': self.currency,
            'category': self.category,
            'brand': self.brand,
            'image_url': self.image_url,
            'product_url': self.product_url,
            'website': self.website,  # NEW
            'website_url': self.website_url,  # NEW
            'in_stock': self.in_stock,
            'rating': self.rating,
            'review_count': self.review_count,
            'created_at': self.created_at.isoformat(),
        }

class Purchase(db.Model):
    """Purchase model for tracking user purchases"""
    __tablename__ = 'purchases'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    product_id = db.Column(db.Integer, db.ForeignKey('products.id'), nullable=False, index=True)
    quantity = db.Column(db.Integer, default=1)
    purchase_date = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    price_paid = db.Column(db.Float)
    
    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'product_id': self.product_id,
            'quantity': self.quantity,
            'purchase_date': self.purchase_date.isoformat(),
            'price_paid': self.price_paid,
        }

class Rating(db.Model):
    """Rating model for user product ratings"""
    __tablename__ = 'ratings'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    product_id = db.Column(db.Integer, db.ForeignKey('products.id'), nullable=False, index=True)
    rating = db.Column(db.Integer, nullable=False)  # 1-5 stars
    review = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    __table_args__ = (db.UniqueConstraint('user_id', 'product_id', name='unique_user_product_rating'),)
    
    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'product_id': self.product_id,
            'rating': self.rating,
            'review': self.review,
            'created_at': self.created_at.isoformat(),
        }

class ProductView(db.Model):
    """Product view tracking for user behavior"""
    __tablename__ = 'product_views'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    product_id = db.Column(db.Integer, db.ForeignKey('products.id'), nullable=False, index=True)
    view_date = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    time_spent = db.Column(db.Integer, default=0)  # in seconds
    
    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'product_id': self.product_id,
            'view_date': self.view_date.isoformat(),
            'time_spent': self.time_spent,
        }

class Recommendation(db.Model):
    """Cached recommendations"""
    __tablename__ = 'recommendations'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    product_id = db.Column(db.Integer, db.ForeignKey('products.id'), nullable=False, index=True)
    score = db.Column(db.Float, nullable=False)  # Recommendation score
    reason = db.Column(db.String(255))  # Why this was recommended
    generated_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    
    __table_args__ = (db.UniqueConstraint('user_id', 'product_id', name='unique_user_product_rec'),)
    
    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'product_id': self.product_id,
            'score': self.score,
            'reason': self.reason,
            'generated_at': self.generated_at.isoformat(),
        }
