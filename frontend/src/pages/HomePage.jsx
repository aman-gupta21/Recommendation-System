import React, { useEffect, useState } from 'react';
import ProductGrid from '../components/ProductGrid';
import api from '../services/api';
import Loading from '../components/Loading';
import { FaExternalLinkAlt } from 'react-icons/fa';

const HomePage = () => {
  const [recommendations, setRecommendations] = useState([]);
  const [trending, setTrending] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchRecommendations();
  }, []);

  const fetchRecommendations = async () => {
    try {
      setLoading(true);
      const token = localStorage.getItem('token');
      
      if (token) {
        const recResponse = await api.getRecommendations(10);
        setRecommendations(recResponse.data.recommendations);
      }

      const trendingResponse = await api.getTrendingProducts(10);
      setTrending(trendingResponse.data.trending_products);
    } catch (error) {
      console.error('Error fetching data:', error);
    } finally {
      setLoading(false);
    }
  };

  const getWebsiteColor = (website) => {
    const colors = {
      'Amazon': 'bg-orange-100 text-orange-800 border-orange-300',
      'Flipkart': 'bg-blue-100 text-blue-800 border-blue-300',
      'eBay': 'bg-red-100 text-red-800 border-red-300',
      'Walmart': 'bg-yellow-100 text-yellow-800 border-yellow-300',
      'AliExpress': 'bg-red-50 text-red-700 border-red-200',
      'Best Buy': 'bg-blue-50 text-blue-700 border-blue-200',
      'Target': 'bg-red-50 text-red-700 border-red-200',
    };
    return colors[website] || 'bg-gray-100 text-gray-800 border-gray-300';
  };

  if (loading) return <Loading />;

  return (
    <div className="bg-white">
      {/* Hero Section */}
      <div className="bg-gradient-to-r from-blue-600 to-blue-800 text-white py-20">
        <div className="container mx-auto px-4 text-center">
          <h1 className="text-5xl font-bold mb-4">AI-Powered Shopping</h1>
          <p className="text-xl text-blue-100">Compare products from all major websites and get smart recommendations</p>
        </div>
      </div>

      <div className="container mx-auto px-4 py-16">
        {/* Personalized Recommendations */}
        {recommendations.length > 0 && (
          <section className="mb-16">
            <div className="mb-8">
              <h2 className="text-3xl font-bold text-gray-900 mb-2">Recommended For You</h2>
              <p className="text-gray-600">Handpicked products based on your preferences - from multiple websites</p>
            </div>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-6">
              {recommendations.map((rec) => (
                <div key={rec.product_id} className="bg-white rounded-lg shadow-md hover:shadow-xl transition-shadow overflow-hidden group">
                  <div className="relative overflow-hidden bg-gray-100 h-48">
                    <img
                      src={rec.product?.image_url || 'https://via.placeholder.com/300'}
                      alt={rec.product?.name}
                      className="w-full h-full object-cover group-hover:scale-105 transition-transform"
                    />
                    <div className={`absolute top-2 right-2 px-2 py-1 rounded-full text-xs font-bold border ${getWebsiteColor(rec.product?.website || 'Amazon')}`}>
                      {rec.product?.website || 'Amazon'}
                    </div>
                    <div className="absolute top-2 left-2 bg-blue-600 text-white px-2 py-1 rounded text-xs font-semibold">Recommended</div>
                  </div>
                  <div className="p-4">
                    <h3 className="font-semibold line-clamp-2 text-gray-900 mb-2">{rec.product?.name}</h3>
                    <p className="text-blue-600 font-bold text-lg mb-3">${rec.product?.price}</p>
                    <p className="text-xs text-gray-600 italic mb-3">{rec.reason}</p>
                    <a
                      href={rec.product?.website_url || '#'}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="w-full inline-block bg-green-600 text-white py-2 rounded hover:bg-green-700 transition text-center text-sm font-semibold"
                    >
                      Buy on {rec.product?.website} <FaExternalLinkAlt className="inline ml-1" />
                    </a>
                  </div>
                </div>
              ))}
            </div>
          </section>
        )}

        {/* Divider */}
        {recommendations.length > 0 && trending.length > 0 && (
          <div className="my-12 border-t border-gray-200"></div>
        )}

        {/* Trending Products */}
        {trending.length > 0 && (
          <section className="mb-16">
            <div className="mb-8">
              <h2 className="text-3xl font-bold text-gray-900 mb-2">Trending Now</h2>
              <p className="text-gray-600">Best offers across all e-commerce platforms</p>
            </div>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-6">
              {trending.map((product) => (
                <div key={product.id} className="bg-white rounded-lg shadow-md hover:shadow-xl transition-shadow overflow-hidden group">
                  <div className="relative overflow-hidden bg-gray-100 h-48">
                    <img
                      src={product.image_url || 'https://via.placeholder.com/300'}
                      alt={product.name}
                      className="w-full h-full object-cover group-hover:scale-105 transition-transform"
                    />
                    <div className={`absolute top-2 right-2 px-2 py-1 rounded-full text-xs font-bold border ${getWebsiteColor(product.website || 'Amazon')}`}>
                      {product.website || 'Amazon'}
                    </div>
                    <div className="absolute top-2 left-2 bg-orange-500 text-white px-2 py-1 rounded text-xs font-semibold">Trending</div>
                  </div>
                  <div className="p-4">
                    <h3 className="font-semibold line-clamp-2 text-gray-900 mb-2">{product.name}</h3>
                    <p className="text-blue-600 font-bold text-lg mb-3">${product.price}</p>
                    <a
                      href={product.website_url || '#'}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="w-full inline-block bg-green-600 text-white py-2 rounded hover:bg-green-700 transition text-center text-sm font-semibold"
                    >
                      Buy on {product.website} <FaExternalLinkAlt className="inline ml-1" />
                    </a>
                  </div>
                </div>
              ))}
            </div>
          </section>
        )}

        {/* All Products */}
        <section>
          <div className="mb-8">
            <h2 className="text-3xl font-bold text-gray-900 mb-2">Browse All Products</h2>
            <p className="text-gray-600">Explore our complete catalog</p>
          </div>
          <ProductGrid />
        </section>
      </div>
    </div>
  );
};

export default HomePage;
