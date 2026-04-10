import React, { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import api from '../services/api';
import Loading from '../components/Loading';
import { FaStar } from 'react-icons/fa';

const ProductDetailPage = () => {
  const { id } = useParams();
  const [product, setProduct] = useState(null);
  const [similar, setSimilar] = useState([]);
  const [rating, setRating] = useState(0);
  const [review, setReview] = useState('');
  const [loading, setLoading] = useState(true);
  const [submitLoading, setSubmitLoading] = useState(false);

  useEffect(() => {
    fetchProduct();
  }, [id]);

  const fetchProduct = async () => {
    try {
      setLoading(true);
      const productResponse = await api.getProduct(id);
      setProduct(productResponse.data);

      const similarResponse = await api.getSimilarProductsDetailed(id);
      setSimilar(similarResponse.data.similar_products);

      // Track product view
      await api.trackProductView(id);
    } catch (error) {
      console.error('Error fetching product:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleRateProduct = async (e) => {
    e.preventDefault();
    if (!rating) {
      alert('Please select a rating');
      return;
    }

    setSubmitLoading(true);
    try {
      await api.rateProduct(id, rating, review);
      alert('Product rated successfully!');
      setRating(0);
      setReview('');
    } catch (error) {
      alert(error.response?.data?.message || 'Error rating product');
    } finally {
      setSubmitLoading(false);
    }
  };

  if (loading) return <Loading />;
  if (!product) return <div className="text-center py-8">Product not found</div>;

  return (
    <div className="container mx-auto px-4 py-8">
      <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
        {/* Product Image */}
        <div className="md:col-span-1">
          <img
            src={product.image_url || 'https://via.placeholder.com/500'}
            alt={product.name}
            className="w-full rounded-lg"
          />
        </div>

        {/* Product Details */}
        <div className="md:col-span-2">
          <h1 className="text-3xl font-bold mb-4">{product.name}</h1>

          <div className="flex items-center gap-4 mb-6">
            <div className="flex items-center">
              <FaStar className="text-yellow-400" />
              <span className="ml-2 text-lg">{product.rating || 'N/A'}</span>
            </div>
            <span className="text-gray-600">({product.review_count} reviews)</span>
          </div>

          <div className="mb-6">
            <span className="text-4xl font-bold text-blue-600">${product.price}</span>
            <span className="ml-4 text-gray-600">{product.currency}</span>
          </div>

          <div className="mb-6">
            <span
              className={`px-4 py-2 rounded text-white font-semibold ${
                product.in_stock ? 'bg-green-600' : 'bg-red-600'
              }`}
            >
              {product.in_stock ? '✓ In Stock' : '✗ Out of Stock'}
            </span>
          </div>

          <div className="mb-6 p-4 bg-gray-100 rounded">
            <h3 className="font-semibold mb-2">Description</h3>
            <p className="text-gray-700">{product.description}</p>
          </div>

          <div className="grid grid-cols-2 gap-4 mb-6">
            <div>
              <h4 className="font-semibold text-gray-600">Category</h4>
              <p className="text-lg">{product.category}</p>
            </div>
            <div>
              <h4 className="font-semibold text-gray-600">Brand</h4>
              <p className="text-lg">{product.brand}</p>
            </div>
          </div>

          <button className="w-full bg-blue-600 text-white py-3 rounded-lg font-bold hover:bg-blue-700 mb-6">
            Add to Cart
          </button>

          {/* Rating Section */}
          <div className="border-t pt-6">
            <h3 className="text-2xl font-bold mb-4">Rate This Product</h3>
            <form onSubmit={handleRateProduct}>
              <div className="mb-4">
                <label className="block text-gray-700 mb-2">Rating</label>
                <select
                  value={rating}
                  onChange={(e) => setRating(Number(e.target.value))}
                  className="w-full border rounded px-3 py-2"
                >
                  <option value="0">Select rating</option>
                  <option value="1">1 Star</option>
                  <option value="2">2 Stars</option>
                  <option value="3">3 Stars</option>
                  <option value="4">4 Stars</option>
                  <option value="5">5 Stars</option>
                </select>
              </div>

              <div className="mb-4">
                <label className="block text-gray-700 mb-2">Review (Optional)</label>
                <textarea
                  value={review}
                  onChange={(e) => setReview(e.target.value)}
                  className="w-full border rounded px-3 py-2"
                  rows="4"
                  placeholder="Share your thoughts..."
                />
              </div>

              <button
                type="submit"
                disabled={submitLoading}
                className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700 disabled:opacity-50"
              >
                {submitLoading ? 'Submitting...' : 'Submit Rating'}
              </button>
            </form>
          </div>
        </div>
      </div>

      {/* Similar Products */}
      {similar.length > 0 && (
        <section className="mt-12">
          <h2 className="text-2xl font-bold mb-6">Similar Products</h2>
          <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
            {similar.map((product) => (
              <div key={product.id} className="bg-white rounded-lg shadow-md p-4">
                <img
                  src={product.image_url || 'https://via.placeholder.com/300'}
                  alt={product.name}
                  className="w-full h-40 object-cover rounded"
                />
                <h3 className="mt-3 font-semibold line-clamp-2">{product.name}</h3>
                <p className="text-blue-600 font-bold mt-2">${product.price}</p>
              </div>
            ))}
          </div>
        </section>
      )}
    </div>
  );
};

export default ProductDetailPage;
