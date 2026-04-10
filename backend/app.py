from flask import Flask
from flask_cors import CORS
from config import config
import os
from models.database import db
from routes.auth import auth_bp
from routes.products import products_bp
from routes.recommendations import recommendations_bp

def create_app(config_name=None):
    """Application factory"""
    
    if config_name is None:
        config_name = os.environ.get('FLASK_ENV', 'development')
    
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    # Initialize extensions
    db.init_app(app)
    CORS(app)
    
    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(products_bp)
    app.register_blueprint(recommendations_bp)
    
    # Create tables
    with app.app_context():
        db.create_all()
    
    # Register error handlers
    @app.errorhandler(404)
    def not_found(error):
        return {'message': 'Resource not found'}, 404
    
    @app.errorhandler(500)
    def server_error(error):
        return {'message': 'Internal server error'}, 500
    
    @app.route('/api/health', methods=['GET'])
    def health_check():
        return {'status': 'healthy'}, 200
    
    @app.route('/api/init-sample-data', methods=['GET', 'POST'])
    def init_sample_data():
        """Initialize database with data from selected source"""
        try:
            from models.database import Product
            
            # Determine data source
            use_internet = os.getenv('USE_INTERNET_DATA', 'False') == 'True'
            use_google_api = os.getenv('USE_GOOGLE_API', 'False') == 'True'
            
            # Clear existing data
            db.drop_all()
            db.create_all()
            
            products_to_load = []
            source_name = 'sample'
            
            # Source 1: Internet (FakeStore, Open Library, PokeAPI)
            if use_internet:
                try:
                    from services.internet_data_service import InternetDataService
                    internet_service = InternetDataService()
                    products_to_load = internet_service.fetch_multiple_sources()
                    source_name = 'internet (FakeStore + OpenLibrary + PokeAPI)'
                except Exception as e:
                    print(f"Internet fetch failed: {e}, falling back to sample data")
                    from services.google_shopping_service import SampleProductGenerator
                    generator = SampleProductGenerator()
                    products_to_load = generator.generate_sample_products(count=100)
                    source_name = 'sample (fallback)'
            
            # Source 2: Google Shopping API
            elif use_google_api:
                try:
                    from services.google_shopping_service import GoogleShoppingService
                    api_key = os.getenv('GOOGLE_API_KEY')
                    merchant_id = os.getenv('GOOGLE_MERCHANT_ID')
                    
                    if api_key and merchant_id:
                        google_service = GoogleShoppingService(api_key, merchant_id)
                        products_to_load = google_service.get_products()
                        source_name = 'Google Shopping API'
                    else:
                        raise ValueError("Missing Google API credentials")
                except Exception as e:
                    print(f"Google API failed: {e}, falling back to sample data")
                    from services.google_shopping_service import SampleProductGenerator
                    generator = SampleProductGenerator()
                    products_to_load = generator.generate_sample_products(count=100)
                    source_name = 'sample (fallback)'
            
            # Source 3: Sample Data (default)
            else:
                from services.google_shopping_service import SampleProductGenerator
                generator = SampleProductGenerator()
                products_to_load = generator.generate_sample_products(count=100)
                source_name = 'sample data'
            
            # Add products to database
            product_count = 0
            for product_data in products_to_load:
                product = Product(**product_data)
                db.session.add(product)
                product_count += 1
            
            db.session.commit()
            
            return {
                'message': f'Data initialized from {source_name}',
                'products_created': product_count,
                'source': source_name,
                'data_sources': ['FakeStore', 'OpenLibrary', 'PokeAPI']
            }, 201
        
        except Exception as e:
            db.session.rollback()
            import traceback
            print(traceback.format_exc())
            return {
                'message': 'Error initializing data',
                'error': str(e)
            }, 500
    
    @app.route('/api/init-internet-data', methods=['GET', 'POST'])
    def init_internet_data():
        """Initialize database with real internet data"""
        try:
            from models.database import Product
            from services.internet_data_service import InternetDataService
            
            # Clear existing data
            db.drop_all()
            db.create_all()
            
            # Fetch from internet
            internet_service = InternetDataService()
            products_to_load = internet_service.fetch_multiple_sources()
            
            if not products_to_load:
                return {
                    'message': 'No products fetched from internet',
                    'error': 'Check internet connection and API availability'
                }, 500
            
            # Add products to database
            for product_data in products_to_load:
                product = Product(**product_data)
                db.session.add(product)
            
            db.session.commit()
            
            return {
                'message': 'Internet data initialized successfully',
                'products_created': len(products_to_load),
                'sources': ['FakeStore', 'OpenLibrary', 'PokeAPI'],
                'categories': len(set(p['category'] for p in products_to_load))
            }, 201
        
        except Exception as e:
            db.session.rollback()
            import traceback
            print(traceback.format_exc())
            return {
                'message': 'Error initializing internet data',
                'error': str(e)
            }, 500
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)
