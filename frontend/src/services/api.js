import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000/api';

class ApiClient {
  constructor() {
    this.client = axios.create({
      baseURL: API_BASE_URL,
      headers: {
        'Content-Type': 'application/json',
      },
    });

    // Add token to requests
    this.client.interceptors.request.use((config) => {
      const token = localStorage.getItem('token');
      if (token) {
        config.headers.Authorization = `Bearer ${token}`;
      }
      return config;
    });

    // Handle errors
    this.client.interceptors.response.use(
      (response) => response,
      (error) => {
        if (error.response?.status === 401) {
          localStorage.removeItem('token');
          localStorage.removeItem('user');
          window.location.href = '/login';
        }
        return Promise.reject(error);
      }
    );
  }

  // Auth endpoints
  register(email, username, password, firstName, lastName) {
    return this.client.post('/auth/register', {
      email,
      username,
      password,
      first_name: firstName,
      last_name: lastName,
    });
  }

  login(email, password) {
    return this.client.post('/auth/login', { email, password });
  }

  getCurrentUser() {
    return this.client.get('/auth/me');
  }

  // Products endpoints
  getProducts(page = 1, perPage = 20, filters = {}) {
    return this.client.get('/products', {
      params: { page, per_page: perPage, ...filters },
    });
  }

  getProduct(id) {
    return this.client.get(`/products/${id}`);
  }

  getSimilarProducts(id) {
    return this.client.get(`/products/${id}/similar`);
  }

  getCategories() {
    return this.client.get('/products/categories');
  }

  getBrands() {
    return this.client.get('/products/brands');
  }

  searchProducts(query) {
    return this.client.get('/products/search', {
      params: { q: query },
    });
  }

  rateProduct(productId, rating, review = '') {
    return this.client.post(`/products/${productId}/rate`, { rating, review });
  }

  // Recommendations endpoints
  getRecommendations(count = 10) {
    return this.client.get('/recommendations/for-user', {
      params: { count },
    });
  }

  getTrendingProducts(count = 10, period = '7') {
    return this.client.get('/recommendations/trending', {
      params: { count, period },
    });
  }

  getSimilarProductsDetailed(productId) {
    return this.client.get(`/recommendations/similar/${productId}`);
  }

  trackProductView(productId, timeSpent = 0) {
    return this.client.post('/recommendations/track-view', {
      product_id: productId,
      time_spent: timeSpent,
    });
  }
}

export default new ApiClient();
