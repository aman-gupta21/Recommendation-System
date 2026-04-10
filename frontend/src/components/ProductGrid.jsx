import React, { useEffect, useState } from 'react';
import api from '../services/api';
import ProductCard from './ProductCard';
import Loading from './Loading';

const ProductGrid = ({ category = null, brand = null, search = null }) => {
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [page, setPage] = useState(1);
  const [totalPages, setTotalPages] = useState(1);

  useEffect(() => {
    fetchProducts();
  }, [category, brand, search, page]);

  const fetchProducts = async () => {
    try {
      setLoading(true);
      const filters = {
        ...(category && { category }),
        ...(brand && { brand }),
        ...(search && { search }),
      };
      const response = await api.getProducts(page, 20, filters);
      setProducts(response.data.products);
      setTotalPages(response.data.pages);
    } catch (error) {
      console.error('Error fetching products:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) return <Loading />;

  return (
    <div className="container mx-auto px-4 py-8">
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {products.map((product) => (
          <ProductCard key={product.id} product={product} />
        ))}
      </div>

      {/* Pagination */}
      <div className="flex justify-center gap-2 mt-8">
        {Array.from({ length: totalPages }, (_, i) => i + 1).map((p) => (
          <button
            key={p}
            onClick={() => setPage(p)}
            className={`px-4 py-2 rounded ${
              p === page
                ? 'bg-blue-600 text-white'
                : 'bg-gray-200 hover:bg-gray-300'
            }`}
          >
            {p}
          </button>
        ))}
      </div>
    </div>
  );
};

export default ProductGrid;
