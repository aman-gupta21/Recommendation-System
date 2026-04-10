import React from 'react';
import { Link } from 'react-router-dom';
import { FaStar, FaShoppingCart, FaExternalLinkAlt } from 'react-icons/fa';

const ProductCard = ({ product }) => {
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

  return (
    <div className="bg-white rounded-lg shadow-md hover:shadow-xl transition-shadow overflow-hidden group">
      <div className="relative overflow-hidden bg-gray-100 h-48">
        <Link to={`/product/${product.id}`}>
          <img
            src={product.image_url || 'https://via.placeholder.com/300'}
            alt={product.name}
            className="w-full h-full object-cover group-hover:scale-105 transition-transform"
          />
        </Link>
        {/* Website Badge */}
        <div className={`absolute top-2 right-2 px-3 py-1 rounded-full text-xs font-bold border ${getWebsiteColor(product.website || 'Amazon')}`}>
          {product.website || 'Amazon'}
        </div>
      </div>

      <div className="p-4">
        <Link
          to={`/product/${product.id}`}
          className="text-lg font-semibold text-gray-800 hover:text-blue-600 line-clamp-2"
        >
          {product.name}
        </Link>

        <div className="mt-2 flex items-center gap-2">
          <div className="flex items-center">
            <FaStar className="text-yellow-400" />
            <span className="ml-1 text-sm">{product.rating || 'N/A'}</span>
          </div>
          <span className="text-xs text-gray-500">({product.review_count} reviews)</span>
        </div>

        <div className="mt-3">
          <span className="text-2xl font-bold text-blue-600">${product.price}</span>
          <span className="ml-2 text-sm text-gray-600">{product.currency}</span>
        </div>

        <div className="mt-2">
          <span
            className={`text-xs px-2 py-1 rounded ${
              product.in_stock
                ? 'bg-green-100 text-green-800'
                : 'bg-red-100 text-red-800'
            }`}
          >
            {product.in_stock ? 'In Stock' : 'Out of Stock'}
          </span>
        </div>

        {/* Two Buttons */}
        <div className="mt-4 flex gap-2">
          <button className="flex-1 bg-blue-600 text-white py-2 rounded hover:bg-blue-700 transition flex items-center justify-center gap-2 text-sm">
            <FaShoppingCart /> Cart
          </button>
          <a
            href={product.website_url || '#'}
            target="_blank"
            rel="noopener noreferrer"
            className="flex-1 bg-green-600 text-white py-2 rounded hover:bg-green-700 transition flex items-center justify-center gap-2 text-sm font-semibold"
          >
            Buy <FaExternalLinkAlt className="text-xs" />
          </a>
        </div>
      </div>
    </div>
  );
};

export default ProductCard;
