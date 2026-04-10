# Deployment Guide

This guide covers deploying the AI-powered e-commerce recommendation system to production.

## Pre-Deployment Checklist

- [ ] Update all dependencies to latest stable versions
- [ ] Set production-grade database (PostgreSQL recommended)
- [ ] Configure JWT secrets and API keys
- [ ] Enable password hashing (werkzeug)
- [ ] Set up logging and monitoring
- [ ] Configure HTTPS/SSL certificates
- [ ] Test all features in staging environment
- [ ] Set up backup and recovery procedures
- [ ] Configure CORS for production domains

## Backend Deployment

### Option 1: Heroku

```bash
# Install Heroku CLI
# Create Heroku app
heroku create your-app-name

# Configure environment variables
heroku config:set FLASK_ENV=production
heroku config:set DATABASE_URL=<your-postgres-url>
heroku config:set JWT_SECRET=<your-secret>
heroku config:set SECRET_KEY=<your-key>

# Deploy
git push heroku main

# View logs
heroku logs -t
```

### Option 2: AWS Elastic Beanstalk

```bash
# Install EB CLI
pip install awsebcli

# Initialize
eb init -p python-3.9 recommendation-system

# Create environment
eb create production

# Deploy
eb deploy
```

### Option 3: DigitalOcean App Platform

```bash
# Push code to GitHub
git push origin main

# Connect to DigitalOcean
# Select repository and branch
# Configure build commands:
# - pip install -r backend/requirements.txt
# Configure run command:
# - cd backend && gunicorn app:app
```

### Option 4: Docker Container

```dockerfile
# backend/Dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV FLASK_ENV=production
ENV PYTHONUNBUFFERED=1

EXPOSE 5000

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

```bash
# Build and run
docker build -t recommendation-backend ./backend
docker run -p 5000:5000 \
  -e DATABASE_URL=<db-url> \
  -e JWT_SECRET=<secret> \
  recommendation-backend
```

## Frontend Deployment

### Option 1: Vercel

```bash
# Install Vercel CLI
npm install -g vercel

# Deploy from frontend directory
cd frontend
vercel
```

Configure environment in Vercel dashboard:
```
REACT_APP_API_URL=https://your-backend-url/api
```

### Option 2: Netlify

```bash
# Install Netlify CLI
npm install -g netlify-cli

# Deploy
cd frontend
netlify deploy --prod --dir=build
```

### Option 3: GitHub Pages

```bash
# Update package.json
# "homepage": "https://username.github.io/repo-name"

# Build
npm run build

# Deploy
npm install --save-dev gh-pages
npm run deploy
```

### Option 4: AWS S3 + CloudFront

```bash
# Build frontend
npm run build

# Upload to S3
aws s3 sync build/ s3://your-bucket-name/ --delete

# Invalidate CloudFront
aws cloudfront create-invalidation \
  --distribution-id <YOUR-DIST-ID> \
  --paths "/*"
```

## Database Setup

### PostgreSQL (Recommended for Production)

```bash
# Create database
createdb recommendation_system

# Set connection string
export DATABASE_URL="postgresql://user:password@localhost/recommendation_system"

# Initialize schema
python -c "from app import create_app; app = create_app(); app.test_client().get('/api/health')"
```

### AWS RDS

```bash
# Create RDS instance via AWS Console
# Get connection string

# Update .env
DATABASE_URL=postgresql://user:password@rds-instance.aws.com:5432/recommendation_system
```

## Configuration for Production

### Backend config.py Updates

```python
class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False
    
    # Strong secret keys
    SECRET_KEY = os.environ.get('SECRET_KEY')
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET')
    
    # PostgreSQL database
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL')
    SQLALCHEMY_ENGINE_OPTIONS = {
        'pool_size': 10,
        'pool_recycle': 3600,
        'pool_pre_ping': True,
    }
    
    # CORS for production domain
    CORS_ORIGINS = os.environ.get('ALLOWED_ORIGINS', '*').split(',')
```

### Frontend .env.production

```
REACT_APP_API_URL=https://api.yourdomain.com
REACT_APP_ENVIRONMENT=production
```

## Monitoring & Logging

### Logging Setup

```python
# backend/app.py
import logging
from logging.handlers import RotatingFileHandler

if not app.debug:
    if not os.path.exists('logs'):
        os.mkdir('logs')
    
    file_handler = RotatingFileHandler(
        'logs/app.log',
        maxBytes=10240000,
        backupCount=10
    )
    file_handler.setFormatter(logging.Formatter(
        '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
    ))
    file_handler.setLevel(logging.INFO)
    app.logger.addHandler(file_handler)
```

### New Relic Integration

```bash
# Install
pip install newrelic

# Configure
export NEW_RELIC_CONFIG_FILE=newrelic.ini
export NEW_RELIC_ENVIRONMENT=production
export NEW_RELIC_LICENSE_KEY=<your-key>

# Run
newrelic-admin run-program gunicorn app:app
```

### Sentry Error Tracking

```python
import sentry_sdk
from sentry_sdk.integrations.flask import FlaskIntegration

sentry_sdk.init(
    dsn="https://<key>@sentry.io/<project>",
    integrations=[FlaskIntegration()],
    traces_sample_rate=1.0
)
```

## Performance Optimization

### Caching

```python
# Backend: Redis caching
from flask_caching import Cache

cache = Cache(app, config={'CACHE_TYPE': 'redis'})

@app.route('/api/products')
@cache.cached(timeout=300)  # Cache for 5 minutes
def get_products():
    ...
```

### CDN for Static Files

```python
# Frontend: Use CDN URLs
// index.html
<img src="https://cdn.yourdomain.com/products/image.jpg" />
```

### Database Connection Pooling

```python
# Configured in ProductionConfig
SQLALCHEMY_ENGINE_OPTIONS = {
    'pool_size': 10,
    'pool_recycle': 3600,
}
```

## Security Best Practices

1. **HTTPS Only**
   ```python
   @app.before_request
   def redirect_to_https():
       if not request.is_secure:
           return redirect(request.url.replace('http://', 'https://'))
   ```

2. **Rate Limiting**
   ```python
   from flask_limiter import Limiter
   limiter = Limiter(app, key_func=lambda: request.remote_addr)
   
   @app.route('/api/auth/login')
   @limiter.limit("5 per minute")
   def login():
       ...
   ```

3. **CORS Configuration**
   ```python
   CORS(app, resources={
       r"/api/*": {
           "origins": ["https://yourdomain.com"],
           "methods": ["GET", "POST", "PUT", "DELETE"],
           "credentials": True
       }
   })
   ```

4. **Password Hashing**
   ```python
   from werkzeug.security import generate_password_hash, check_password_hash
   
   user.password_hash = generate_password_hash(password)
   check_password_hash(user.password_hash, password)
   ```

5. **SQL Injection Prevention**
   - Using SQLAlchemy ORM prevents SQL injection
   - Always use parameterized queries

## Backup & Recovery

### Database Backups

```bash
# PostgreSQL daily backup
0 2 * * * pg_dump recommendation_system | gzip > /backups/db_$(date +%Y%m%d).sql.gz

# AWS RDS automated backups
# Configured in RDS dashboard for 30-day retention
```

### Application Code Backup

```bash
# Git tags for releases
git tag -a v1.0.0 -m "Production release"
git push origin v1.0.0
```

## Monitoring Checklist

- [ ] Backend uptime monitoring
- [ ] Database performance monitoring
- [ ] Frontend error tracking
- [ ] API response time tracking
- [ ] User engagement metrics
- [ ] Recommendation quality metrics
- [ ] Database backup verification
- [ ] Security updates

## Support & Rollback

### Health Checks

```bash
# Check backend
curl https://api.yourdomain.com/api/health

# Check frontend
curl https://yourdomain.com
```

### Quick Rollback

```bash
# Git rollback
git revert <commit-hash>
git push origin main

# Heroku rollback
heroku releases
heroku rollback v10
```

## Scaling Considerations

### Horizontal Scaling

- Frontend: Serve from multiple CDN edges
- Backend: Run multiple instances behind load balancer
- Database: RDS Multiple-AZ deployment

### Vertical Scaling

- Increase server resources (CPU, RAM)
- Increase database instance size
- Use larger EC2 instances

### Microservices Architecture

Consider splitting into:
- Authentication service
- Product service
- Recommendation service
- User service

---

For more information, see [README.md](../README.md) and [QUICKSTART.md](../QUICKSTART.md)
