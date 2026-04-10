import React, { useEffect, useState } from 'react';
import { useSearchParams, Link } from 'react-router-dom';
import api from '../services/api';
import Loading from '../components/Loading';
import { FaExternalLinkAlt, FaCheckCircle, FaTimesCircle } from 'react-icons/fa';

const SearchResultsPage = () => {
  const [searchParams] = useSearchParams();
  const query = searchParams.get('q');
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(true);
  const [count, setCount] = useState(0);

  useEffect(() => {
    if (query) {
      fetchSearchResults();
    }
  }, [query]);

  const fetchSearchResults = async () => {
    try {
      setLoading(true);
      const response = await api.searchProducts(query);
      setResults(response.data.results || []);
      setCount(response.data.count || 0);
    } catch (error) {
      console.error('Error searching products:', error);
      setResults([]);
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
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <div className="bg-gradient-to-r from-blue-600 to-blue-800 text-white py-12">
        <div className="container mx-auto px-4">
          <h1 className="text-4xl font-bold mb-2">Search Results</h1>
          <p className="text-xl text-blue-100">
            Found <span className="font-bold">{count}</span> product{count !== 1 ? 's' : ''} for "<span className="font-bold">{query}</span>"
          </p>
        </div>
      </div>

      <div className="container mx-auto px-4 py-12">
        {count === 0 ? (
          <div className="bg-white rounded-lg shadow-md p-12 text-center">
            <h2 className="text-2xl font-bold text-gray-800 mb-4">No products found</h2>
            <p className="text-gray-600 mb-6">Try adjusting your search terms or browse our categories</p>
            <Link to="/products" className="inline-block bg-blue-600 text-white px-6 py-3 rounded-lg hover:bg-blue-700">
              Browse All Products
            </Link>
          </div>
        ) : (
          <div className="space-y-6">
            {results.map((product, index) => (
              <div key={index} className="bg-white rounded-lg shadow-md overflow-hidden hover:shadow-xl transition-shadow">
                <div className="flex flex-col md:flex-row gap-6 p-6">
                  {/* Product Image */}
                  <div className="md:w-1/4">
                    <img
                      src={product.image_url || 'https://via.placeholder.com/300'}
                      alt={product.name}
                      className="w-full h-48 object-cover rounded-lg"
                    />
                  </div>

                  {/* Product Info */}
                  <div className="md:w-3/4">
                    <Link to={`/product/${product.offers[0]?.id}`} className="text-2xl font-bold text-gray-900 hover:text-blue-600 mb-2 block">
                      {product.name}
                    </Link>

                    <div className="mb-3">
                      <span className="inline-block bg-gray-100 text-gray-800 px-3 py-1 rounded text-sm mr-2 mb-2">
                        {product.category}
                      </span>
                      <span className="inline-block bg-gray-100 text-gray-800 px-3 py-1 rounded text-sm mb-2">
                        Brand: {product.brand}
                      </span>
                    </div>

                    <p className="text-gray-600 mb-4">{product.description}</p>

                    {/* Rating */}
                    <div className="mb-4">
                      <span className="text-yellow-400 font-bold mr-2">★ {product.rating}</span>
                      <span className="text-gray-600 text-sm">({product.review_count} reviews)</span>
                    </div>

                    {/* Price Comparison */}
                    <div className="mb-4">
                      <h3 className="font-bold text-lg text-gray-900 mb-3">Price Comparison from {product.offers.length} website{product.offers.length > 1 ? 's' : ''}</h3>
                      
                      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
                        {product.offers.map((offer) => (
                          <a
                            key={offer.id}
                            href={offer.website_url || '#'}
                            target="_blank"
                            rel="noopener noreferrer"
                            className={`p-4 rounded-lg border-2 transition-all transform hover:scale-105 ${getWebsiteColor(offer.website)}`}
                          >
                            <div className="font-bold text-sm mb-2">{offer.website}</div>
                            <div className="text-2xl font-bold mb-2">${offer.price}</div>
                            <div className="flex items-center gap-2 text-xs mb-3">
                              {offer.in_stock ? (
                                <><FaCheckCircle className="text-green-600" /> In Stock</>
                              ) : (
                                <><FaTimesCircle className="text-red-600" /> Out of Stock</>
                              )}
                            </div>
                            <div className="flex items-center justify-center gap-1 text-xs font-semibold hover:underline">
                              Buy Now <FaExternalLinkAlt />
                            </div>
                          </a>
                        ))}
                      </div>
                    </div>

                    {/* Best Deal Indicator */}
                    <div className="border-t pt-3">
                      <p className="text-green-600 font-bold">
                        💰 Best Price: ${product.min_price} on {product.offers.find(o => o.price === product.min_price)?.website}
                      </p>
                      {product.max_price > product.min_price && (
                        <p className="text-gray-600 text-sm">
                          (Save ${(product.max_price - product.min_price).toFixed(2)} vs highest price)
                        </p>
                      )}
                    </div>
                  </div>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

export default SearchResultsPage;
