import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { FaBars, FaTimes, FaSearch } from 'react-icons/fa';

const Navbar = ({ user, onLogout }) => {
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
  const [searchQuery, setSearchQuery] = useState('');
  const navigate = useNavigate();

  const handleSearch = (e) => {
    e.preventDefault();
    if (searchQuery.trim()) {
      navigate(`/search?q=${encodeURIComponent(searchQuery)}`);
      setSearchQuery('');
    }
  };

  return (
    <nav className="bg-blue-600 text-white shadow-lg">
      <div className="container mx-auto px-4 py-4">
        {/* Top Row */}
        <div className="flex justify-between items-center mb-3 md:mb-0">
          <Link to="/" className="text-2xl font-bold">
            E-Commerce AI
          </Link>

          {/* Desktop Menu */}
          <div className="hidden md:flex gap-6 items-center">
            <Link to="/" className="hover:text-blue-100">Home</Link>
            <Link to="/products" className="hover:text-blue-100">Products</Link>
            
            {user ? (
              <>
                <span className="text-blue-100">{user.username}</span>
                <button
                  onClick={onLogout}
                  className="bg-red-600 px-4 py-2 rounded hover:bg-red-700"
                >
                  Logout
                </button>
              </>
            ) : (
              <>
                <Link to="/login" className="hover:text-blue-100">Login</Link>
                <Link to="/register" className="bg-white text-blue-600 px-4 py-2 rounded hover:bg-blue-100">
                  Register
                </Link>
              </>
            )}
          </div>

          {/* Mobile Menu Button */}
          <button
            className="md:hidden"
            onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
          >
            {mobileMenuOpen ? <FaTimes /> : <FaBars />}
          </button>
        </div>

        {/* Search Bar */}
        <form onSubmit={handleSearch} className="flex gap-2">
          <div className="flex-1 flex items-center bg-white rounded-lg overflow-hidden">
            <input
              type="text"
              placeholder="Search products, compare prices..."
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              className="flex-1 px-4 py-2 text-gray-800 focus:outline-none"
            />
            <button type="submit" className="px-4 py-2 bg-blue-600 text-white hover:bg-blue-700">
              <FaSearch />
            </button>
          </div>
        </form>
      </div>

      {/* Mobile Menu */}
      {mobileMenuOpen && (
        <div className="md:hidden bg-blue-700 px-4 py-2">
          <Link to="/" className="block py-2 hover:text-blue-100">Home</Link>
          <Link to="/products" className="block py-2 hover:text-blue-100">Products</Link>
          
          {user ? (
            <>
              <span className="block py-2 text-blue-100">{user.username}</span>
              <button
                onClick={() => { onLogout(); setMobileMenuOpen(false); }}
                className="block w-full text-left py-2 px-4 bg-red-600 rounded hover:bg-red-700"
              >
                Logout
              </button>
            </>
          ) : (
            <>
              <Link to="/login" className="block py-2 hover:text-blue-100">Login</Link>
              <Link to="/register" className="block py-2 hover:text-blue-100">Register</Link>
            </>
          )}
        </div>
      )}
    </nav>
  );
};

export default Navbar;
