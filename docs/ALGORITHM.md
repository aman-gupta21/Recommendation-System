# Recommendation Algorithm Documentation

## Overview

The recommendation system uses a hybrid approach combining collaborative filtering and content-based filtering to provide accurate, diverse, and personalized product recommendations.

## Algorithm Components

### 1. Collaborative Filtering

**Concept**: Users with similar preferences will like similar products.

**How it works**:
1. Build a user-product interaction matrix where each cell contains:
   - Purchase: 2.0 (highest weight)
   - Rating: rating/5.0
   - View: 0.5 (lowest weight)
   - No interaction: 0

2. Calculate cosine similarity between users
   ```
   similarity(user_i, user_j) = (u_i · u_j) / (||u_i|| * ||u_j||)
   ```

3. For target user, find most similar users
4. Aggregate products from similar users that target user hasn't rated
5. Score recommendations based on:
   - Similar user's rating
   - Similarity between users
   - Product popularity among similar users

**Advantages**:
- Captures complex user preferences
- Finds unexpected good recommendations
- Works well for popular products

**Limitations**:
- Cold start problem (new users)
- Sparse interaction data
- Scalability issues with many users

### 2. Content-Based Filtering

**Concept**: Users who liked product A will like products similar to A.

**How it works**:
1. Extract features from products:
   - Category
   - Brand
   - Price range
   - Description (TF-IDF vectorization)

2. Build product feature matrix using TF-IDF:
   ```
   TF-IDF(term, doc) = TF(term, doc) × log(total_docs / docs_with_term)
   ```

3. Calculate cosine similarity between products
4. For each product user interacted with, find similar products
5. Aggregate similar products user hasn't seen

**Advantages**:
- No cold start problem
- Explains why item was recommended
- Consistent recommendations

**Limitations**:
- Limited to known features
- Can't discover unexpected categories
- Requires good feature engineering

### 3. Hybrid Score Calculation

**Formula**:
```
recommendation_score = 
  (collaborative_weight × collab_score) + 
  (content_weight × content_score)
```

**Default weights**:
- Collaborative weight: 0.5
- Content weight: 0.5

**Adjustment**:
Edit `backend/config.py`:
```python
COLLABORATIVE_WEIGHT = 0.6  # More emphasis on similar users
CONTENT_WEIGHT = 0.4        # Less emphasis on product similarity
```

## Implementation Details

### User-Product Matrix Construction

```python
interaction_matrix = {}
for user in users:
    user_vector = {}
    for purchase in user.purchases:
        user_vector[purchase.product_id] = 2.0  # Max weight
    for rating in user.ratings:
        if rating.product_id not in user_vector:
            user_vector[rating.product_id] = rating.rating / 5.0
    for view in user.views:
        if view.product_id not in user_vector:
            user_vector[view.product_id] = 0.5 * (time_spent / 300)
    interaction_matrix[user.id] = user_vector
```

### Product Feature Matrix Construction

```python
features = {}
vectorizer = TfidfVectorizer(max_features=50, stop_words='english')

product_texts = [
    f"{p['category']} {p['brand']} {p['description']}" 
    for p in products
]

text_vectors = vectorizer.fit_transform(product_texts)
feature_matrix = text_vectors.toarray()

# Add price feature
for i, product in enumerate(products):
    price_normalized = (product['price'] - min_price) / (max_price - min_price)
    feature_matrix[i].append(price_normalized)
```

### Similarity Calculation

```python
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# User similarity
user_similarity = cosine_similarity(user_matrix)

# Product similarity
product_similarity = cosine_similarity(feature_matrix)

# Recommendation score
for product_id in candidate_products:
    score = 0
    for similar_user_id, similarity in similar_users:
        score += similarity * user_vector[product_id]
    recommendation_dict[product_id] = score
```

## Recommendation Generation Pipeline

```
1. Get User Interaction History
   ├── Purchases (weight: 2.0)
   ├── Ratings (weight: rating/5.0)
   └── Views (weight: 0.5)

2. Calculate Collaborative Recommendations
   ├── Find similar users
   ├── Get their products
   ├── Filter already-seen products
   └── Score by user similarity × product rating

3. Calculate Content-Based Recommendations
   ├── For each user product
   ├── Find similar products
   ├── Filter duplicates
   └── Aggregate similarity scores

4. Hybrid Score Combination
   ├── Apply collaborative weight (0.5)
   ├── Apply content weight (0.5)
   ├── Normalize scores (0-1)
   └── Sort by score

5. Filter & Rank
   ├── Remove seen/rated products
   ├── Remove out-of-stock items
   ├── Sort by final score
   └── Return top N recommendations
```

## Performance Metrics

### Evaluation Metrics

The system can be evaluated using:

1. **Precision@K**: % of top K recommendations user actually liked
2. **Recall@K**: % of user's liked items that appear in top K recommendations
3. **NDCG (Normalized DCG)**: Quality of ranking
4. **Coverage**: % of products that can be recommended
5. **Diversity**: How different recommended products are
6. **Average Rating**: User satisfaction with recommendations

### Running Evaluation

```python
from algorithms.recommender import HybridRecommender

recommender = HybridRecommender(
    collaborative_weight=0.5,
    content_weight=0.5
)

# Get recommendations
recommendations = recommender.get_hybrid_recommendations(
    user_id=1,
    user_product_matrix=matrix,
    product_features=features,
    user_product_history=history,
    n_recommendations=10
)

# Metrics would be calculated against actual user actions
```

## Tuning Parameters

### Collaborative Weight
- **Increase** (0.6-0.8): Better for finding products liked by similar users
- **Decrease** (0.2-0.4): More diverse recommendations

### Content Weight  
- **Increase** (0.6-0.8): More consistent, category-focused recommendations
- **Decrease** (0.2-0.4): More discovery of new categories

### Similarity Threshold
```python
SIMILARITY_THRESHOLD = 0.1  # Minimum similarity to consider
```
- **Increase**: Only very similar items recommended
- **Decrease**: More recommendations, potentially lower quality

### Recommendation Count
```python
MIN_RECOMMENDATIONS = 5
MAX_RECOMMENDATIONS = 20
```

## Cold Start Solutions

### New User Problem

When a new user has no interaction history:

```python
if not user_history:
    # Return popular products
    recommendations = get_popular_products()
    # OR
    # Return random diverse products
    recommendations = get_random_diverse_products()
    # OR
    # Ask for initial preferences
    recommendations = product_categories_selection
```

### New Product Problem

When a product has no user ratings:

```python
# Use content similarity to similar products
if product.rating_count == 0:
    similar = get_content_similar_products(product)
    # Can still be recommended to users who like similar products
```

## Scalability Considerations

### For Large User Base (> 100K users)

1. **Use sparse matrices** instead of dense
2. **Implement caching** for similarity calculations
3. **Batch process** recommendations during off-peak hours
4. **Use approximate* nearest neighbors** (LSH, ball trees)
5. **Implement user clustering** before similarity calculation

### For Large Product Catalog (> 100K products)

1. **Use product clustering** to reduce dimensionality
2. **Index products** by category/brand for faster lookup
3. **Limit comparison set** to category-relevant products
4. **Use approximate similarity** with learned hash functions
5. **Implement periodic, not real-time** recommendations

### Database Optimization

```python
# Create indexes
db.Index('idx_user_product', Purchase.user_id, Purchase.product_id)
db.Index('idx_product_category', Product.category)
db.Index('idx_product_brand', Product.brand)
db.Index('idx_view_date', ProductView.view_date)

# Materialized views for recommendations
db.Index('idx_recommendation_user', Recommendation.user_id)
```

## Troubleshooting

### No Recommendations Returned

1. Check if user has interaction history
2. Verify product feature matrix is not empty
3. Check similarity threshold not too high
4. Ensure database has enough products

### Poor Recommendation Quality

1. **Increase** training data (more user interactions)
2. **Adjust weights** - try 0.7 collab / 0.3 content
3. **Improve features** - add more product attributes
4. **Add new signals** - track clicks, add to cart, etc.

### System Too Slow

1. Enable caching for recommendations
2. Reduce feature vector size (max_features parameter)
3. Use approximate similarity calculations
4. Implement recommendation batching

## References

- Aggarwal, C. C. (2016). *Recommender Systems*. Springer
- Ricci, F., et al. (2011). *Recommender Systems Handbook*. Springer
- Collaborative Filtering: https://en.wikipedia.org/wiki/Collaborative_filtering
- Content-Based Filtering: https://en.wikipedia.org/wiki/Content-based_filtering
