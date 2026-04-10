import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer
from typing import List, Dict, Tuple
import json

class HybridRecommender:
    """Hybrid recommendation engine combining collaborative and content-based filtering"""
    
    def __init__(self, collaborative_weight=0.5, content_weight=0.5):
        self.collaborative_weight = collaborative_weight
        self.content_weight = content_weight
        
    def get_collaborative_recommendations(self, 
                                         user_id: int, 
                                         user_product_matrix: pd.DataFrame,
                                         n_recommendations: int = 10) -> Dict[int, float]:
        """
        Get recommendations using collaborative filtering (user-user similarity)
        """
        try:
            if user_id not in user_product_matrix.index:
                return {}
            
            # Get the user's preferences
            user_preferences = user_product_matrix.loc[user_id]
            
            # Calculate similarity between users
            similarity_matrix = cosine_similarity(user_product_matrix)
            user_idx = user_product_matrix.index.get_loc(user_id)
            user_similarities = similarity_matrix[user_idx]
            
            # Find similar users
            similar_users_idx = user_similarities.argsort()[-n_recommendations-1:-1][::-1]
            
            recommendations = {}
            for similar_user_idx in similar_users_idx:
                if similar_user_idx == user_idx:
                    continue
                    
                similar_user_id = user_product_matrix.index[similar_user_idx]
                similar_user_prefs = user_product_matrix.loc[similar_user_id]
                
                # Get products the current user hasn't rated
                new_products = similar_user_prefs[user_preferences == 0]
                
                for product_id, rating in new_products.items():
                    if rating > 0:
                        similarity_score = user_similarities[similar_user_idx]
                        if product_id not in recommendations:
                            recommendations[product_id] = 0
                        recommendations[product_id] += similarity_score * rating
            
            # Normalize scores
            if recommendations:
                max_score = max(recommendations.values())
                recommendations = {pid: score / max_score for pid, score in recommendations.items()}
            
            return dict(sorted(recommendations.items(), key=lambda x: x[1], reverse=True)[:n_recommendations])
        
        except Exception as e:
            print(f"Error in collaborative filtering: {e}")
            return {}
    
    def get_content_based_recommendations(self,
                                         product_id: int,
                                         product_features: pd.DataFrame,
                                         n_recommendations: int = 10) -> Dict[int, float]:
        """
        Get recommendations using content-based filtering (product similarity)
        """
        try:
            if product_id not in product_features.index:
                return {}
            
            # Calculate similarity between products
            similarity_matrix = cosine_similarity(product_features)
            product_idx = product_features.index.get_loc(product_id)
            product_similarities = similarity_matrix[product_idx]
            
            # Get similar products
            similar_products_idx = product_similarities.argsort()[-n_recommendations-1:-1][::-1]
            
            recommendations = {}
            for similar_product_idx in similar_products_idx:
                if similar_product_idx == product_idx:
                    continue
                
                similar_product_id = product_features.index[similar_product_idx]
                similarity_score = product_similarities[similar_product_idx]
                
                if similarity_score > 0:
                    recommendations[similar_product_id] = similarity_score
            
            return dict(sorted(recommendations.items(), key=lambda x: x[1], reverse=True)[:n_recommendations])
        
        except Exception as e:
            print(f"Error in content-based filtering: {e}")
            return {}
    
    def get_hybrid_recommendations(self,
                                   user_id: int,
                                   user_product_matrix: pd.DataFrame,
                                   product_features: pd.DataFrame,
                                   user_product_history: Dict[int, float],
                                   n_recommendations: int = 10) -> List[Tuple[int, float, str]]:
        """
        Get hybrid recommendations combining collaborative and content-based approaches
        Returns list of (product_id, score, reason) tuples
        """
        hybrid_scores = {}
        reasons = {}
        
        try:
            # Get collaborative recommendations
            collab_recs = self.get_collaborative_recommendations(user_id, user_product_matrix, n_recommendations)
            
            # For each rated/viewed product, get content-based recommendations
            content_recs_combined = {}
            for product_id in user_product_history.keys():
                content_recs = self.get_content_based_recommendations(product_id, product_features, n_recommendations)
                for rec_product_id, similarity in content_recs.items():
                    if rec_product_id not in content_recs_combined:
                        content_recs_combined[rec_product_id] = 0
                    content_recs_combined[rec_product_id] += similarity
            
            # Normalize content-based scores
            if content_recs_combined:
                max_content_score = max(content_recs_combined.values())
                content_recs_combined = {pid: score / max_content_score for pid, score in content_recs_combined.items()}
            
            # Combine both approaches
            all_recommended_products = set(collab_recs.keys()) | set(content_recs_combined.keys())
            
            for product_id in all_recommended_products:
                collab_score = collab_recs.get(product_id, 0) * self.collaborative_weight
                content_score = content_recs_combined.get(product_id, 0) * self.content_weight
                
                hybrid_scores[product_id] = collab_score + content_score
                
                # Generate reason
                reason_parts = []
                if product_id in collab_recs:
                    reason_parts.append(f"Collaborative ({collab_recs[product_id]:.2f})")
                if product_id in content_recs_combined:
                    reason_parts.append(f"Content-based ({content_recs_combined[product_id]:.2f})")
                
                reasons[product_id] = " + ".join(reason_parts)
            
            # Sort and return top recommendations
            sorted_recs = sorted(hybrid_scores.items(), key=lambda x: x[1], reverse=True)
            
            return [(product_id, score, reasons[product_id]) for product_id, score in sorted_recs[:n_recommendations]]
        
        except Exception as e:
            print(f"Error in hybrid recommendations: {e}")
            return []
    
    @staticmethod
    def extract_features_from_products(products: List[Dict]) -> pd.DataFrame:
        """
        Extract features from products for content-based filtering
        """
        features_list = []
        product_ids = []
        
        for product in products:
            product_ids.append(product['id'])
            
            features = {
                'category': product.get('category', ''),
                'brand': product.get('brand', ''),
                'price_range': int(product.get('price', 0) / 100),  # Bucket prices
                'description': product.get('description', ''),
            }
            features_list.append(features)
        
        # Create TF-IDF vectors for text fields
        df = pd.DataFrame(features_list)
        
        # Combine text fields
        df['text'] = (df['category'].fillna('') + ' ' + 
                     df['brand'].fillna('') + ' ' + 
                     df['description'].fillna(''))
        
        vectorizer = TfidfVectorizer(max_features=50, stop_words='english')
        text_features = vectorizer.fit_transform(df['text']).toarray()
        
        # Add numerical features
        features_df = pd.DataFrame(text_features)
        features_df['price_normalized'] = (df['price_range'] - df['price_range'].min()) / (df['price_range'].max() - df['price_range'].min() + 1)
        
        features_df.index = product_ids
        return features_df
