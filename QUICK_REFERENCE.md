<!-- Quick Reference & Common Tasks -->

# 🚀 Quick Reference Guide

Your AI-powered e-commerce recommendation system is ready to use! Here's how to do common tasks.

## ⚡ Quick Start (1 minute)

### Start the System
**Terminal 1:**
```bash
cd d:\recommendation system\backend
python app.py
```

**Terminal 2:**
```bash
cd d:\recommendation system\frontend
npm start
```

### Access the Application
- Frontend: **http://localhost:3000**
- Backend API: **http://localhost:5000/api**

### Initialize Sample Data
Visit: **http://localhost:5000/api/init-sample-data**
- Creates 100 products across 7 websites
- Returns 201 status on success

---

## 🛍️ Using the Application

### Search for Products
1. Go to **http://localhost:3000**
2. Click search bar in navbar
3. Type product name (e.g., "Electronics", "StyleCo", "TechBrand")
4. Press Enter or click search button
5. See all websites selling that product with prices

### Compare Prices
1. After searching, you'll see results page
2. Scroll right to see price grid
3. Shows 4-5 websites for same product
4. Green highlight = best price
5. Click "Buy on [Website]" to purchase

### View Product Details
1. Click on any product card
2. See full specifications
3. View similar products
4. Add rating/review
5. Click "Buy on [Website]" button

### Create Account
1. Click "Register" in navbar
2. Fill in name, email, password
3. Click "Register" button
4. Redirected to home page (logged in)

### Login
1. Click "Login" in navbar
2. Enter email and password
3. Click "Login" button
4. Access personalized recommendations

### Browse Recommendations
1. Logged in? See "Recommended For You" on home
2. Algorithm analyzes your behavior
3. Shows products tailored to your preferences
4. Based on products you've viewed and rated

---

## 🔧 Common Tasks

### Task 1: Regenerate Sample Data

If you want fresh sample data:

```bash
# Keep terminal running
# Make a request to reinitialize
curl http://localhost:5000/api/init-sample-data
```

Or visit: `http://localhost:5000/api/init-sample-data`

### Task 2: Search via API

Test API directly (useful for debugging):

```bash
# Search for products
curl "http://localhost:5000/api/products/search?q=Electronics"

# List all products
curl "http://localhost:5000/api/products"

# Get single product
curl "http://localhost:5000/api/products/1"
```

### Task 3: Clear Browser Cache

If styling not updating:

**Chrome/Edge:**
- Press `Ctrl+Shift+R` (hard refresh)

**Firefox:**
- Press `Ctrl+Shift+R` (hard refresh)

**Safari:**
- Press `Cmd+Shift+R` (hard refresh)

### Task 4: Reset Backend Database

If database gets corrupted:

```bash
# Stop backend server (Ctrl+C)
# Delete database file
del backend\database.db

# Restart backend
python app.py

# Reinitialize data
curl http://localhost:5000/api/init-sample-data
```

### Task 5: Fix Node.js Issues

If React won't start:

```bash
cd frontend

# Clear cache
npm cache clean --force

# Remove dependencies
rmdir /s /q node_modules
del package-lock.json

# Reinstall
npm install --legacy-peer-deps

# Start
npm start
```

### Task 6: Change Product Data

Edit sample products in backend:

```
backend/services/google_shopping_service.py
```

Find `SAMPLE_PRODUCTS` list and modify products. Then:

```bash
# Delete database
del backend\database.db

# Restart backend - will regenerate with new data
python app.py

# Visit init endpoint
curl http://localhost:5000/api/init-sample-data
```

### Task 7: Add New Website

To add a 8th e-commerce platform:

1. Edit: `backend/services/google_shopping_service.py`
2. Find `_get_website_and_url()` method
3. Add new website to list:
   ```python
   ('NewSite', 'https://newsite.com'),
   ```
4. Update product generation logic
5. Delete database and reinitialize

---

## 📊 Test Search Queries

| Query | What You'll See | Notes |
|-------|-----------------|-------|
| `Electronics` | 14 products | Best for seeing variety |
| `StyleCo` | 4 products | Great price comparison (5 websites each) |
| `TechBrand` | Multiple items | Tests search accuracy |
| `Beauty` | Beauty products | Popular category |
| `Sports` | Sports items | Trending items |
| `Books` | Books | Different price variation |

### Example Search Result
**Query**: "StyleCo Electronics"
```
Found: 1 product on multiple websites

StyleCo Electronics
├─ Category: Electronics
├─ Brand: StyleCo
├─ Rating: 4.2★ (45 reviews)
├─ Websites:
│  ├─ Flipkart: $25.50 ✓ BEST PRICE
│  ├─ AliExpress: $25.50
│  ├─ eBay: $28.50
│  ├─ Best Buy: $28.50
│  └─ Walmart: $31.50
└─ Buy on [Website Buttons]
```

---

## 🐛 Troubleshooting

### Problem: "Port 5000 already in use"

**Windows:**
```bash
# Find process using port 5000
netstat -ano | findstr :5000

# Kill process (replace XXXX with PID)
taskkill /PID XXXX /F

# Restart backend
python app.py
```

**Mac/Linux:**
```bash
# Kill process on port 5000
lsof -ti:5000 | xargs kill -9

# Restart
python app.py
```

### Problem: "Port 3000 already in use"

```bash
# Find and kill process on port 3000
netstat -ano | findstr :3000
taskkill /PID XXXX /F

# Restart frontend
npm start
```

### Problem: Database locked

```bash
# Delete lock file
del backend\database.db

# Restart backend
python app.py

# Reinitialize
curl http://localhost:5000/api/init-sample-data
```

### Problem: CSS not loading

1. Hard refresh browser: `Ctrl+Shift+R`
2. Check browser console (F12)
3. Look for 404 errors for CSS files
4. Ensure frontend is running

### Problem: React component errors

```bash
cd frontend
npm install --legacy-peer-deps
npm start
```

### Problem: Search not working

1. Verify backend is running (port 5000)
2. Check browser console for errors
3. Test API directly:
   ```bash
   curl "http://localhost:5000/api/products/search?q=Electronics"
   ```
4. Ensure sample data initialized

---

## 💡 Pro Tips

### Tip 1: Use Browser DevTools
- Press `F12` to open developer tools
- Check "Network" tab to see API calls
- Check "Console" tab for errors
- Check "Elements" tab to debug CSS

### Tip 2: Test API in PowerShell
```bash
# Simple GET request
curl "http://localhost:5000/api/products"

# Pretty print response
$response = curl "http://localhost:5000/api/products/search?q=Electronics"
$response | ConvertFrom-Json | ConvertTo-Json
```

### Tip 3: Monitor Backend Logs
Keep backend terminal open to see:
- Incoming requests
- Database operations
- Errors and warnings
- Recommendation calculations

### Tip 4: Clear localStorage if Issues
In browser console (F12):
```javascript
localStorage.clear();
location.reload();
```

### Tip 5: Performance Check
- Search completes in < 100ms
- Products load in < 500ms
- Animations run at 60fps
- Mobile layout adjusts instantly

---

## 📱 Mobile Testing

### Test on Phone
1. Find your computer's IP:
   ```bash
   ipconfig | findstr "IPv4"
   ```
2. On phone, visit: `http://YOUR_IP:3000`
3. Test responsive design
4. Try search functionality
5. Check button sizes (touch-friendly)

### Test in Browser
1. Open DevTools (F12)
2. Press `Ctrl+Shift+M` (device toolbar)
3. Select "iPhone SE" or "Pixel 5"
4. Test mobile responsiveness
5. Check animation performance

---

## 🔐 Account Management

### Test Users
Since it's sample data, you can create any account:

```
Email: test@example.com
Password: password123
```

Or create your own:
1. Go to `/register`
2. Fill in details
3. Click register
4. Auto-logged in

### Reset Authentication
If stuck in login:
```javascript
// In browser console (F12)
localStorage.removeItem('token');
localStorage.removeItem('user');
location.href = '/login';
```

---

## 📊 API Reference (Quick)

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/products` | GET | List all products |
| `/products/search?q=X` | GET | Search products |
| `/products/{id}` | GET | Get product details |
| `/products/{id}/similar` | GET | Get similar products |
| `/products/{id}/rate` | POST | Rate product |
| `/auth/register` | POST | Create account |
| `/auth/login` | POST | Login |
| `/recommendations/for-user` | GET | Get recommendations |
| `/recommendations/trending` | GET | Get trending products |
| `/init-sample-data` | GET | Initialize data |

---

## 🎨 Customization Quick Edits

### Change Primary Color (Blue → Green)

Edit `frontend/src/index.css`:
```css
:root {
  --primary-color: #10b981;        /* Change from #2563eb to green */
  --primary-dark: #059669;          /* Change from #1e40af */
  --primary-light: #34d399;         /* Change from #3b82f6 */
}
```

### Change Website Display Name

Edit `frontend/src/pages/SearchResultsPage.jsx`:
```javascript
const getWebsiteColor = (website) => {
  const colors = {
    'Amazon': '#ea580c',          // Edit colors here
    'Flipkart': '#2563eb',
    // ... more websites
  };
  return colors[website] || '#6b7280';
};
```

### Change Products Per Page

Edit `backend/routes/products.py`:
```python
products_per_page = 10  # Change to 20, 25, etc.
```

---

## 📚 File Locations

| Component | Location |
|-----------|----------|
| CSS Styles | `frontend/src/index.css` |
| CSS Theme | `frontend/src/theme.css` |
| Search Page | `frontend/src/pages/SearchResultsPage.jsx` |
| API Service | `frontend/src/services/api.js` |
| Product Service | `backend/services/google_shopping_service.py` |
| Database Models | `backend/models/database.py` |
| API Routes | `backend/routes/products.py` |

---

## ✨ Features At a Glance

**What Works Right Now:**
- ✅ Search products by name
- ✅ Compare prices across 7 websites
- ✅ User registration and login
- ✅ View product details
- ✅ Get recommendations
- ✅ See trending products
- ✅ Rate products
- ✅ Mobile-responsive design
- ✅ Professional styling with animations

**What's Coming Soon:**
- 🔮 Shopping cart (frontend ready, backend can extend)
- 🔮 Order history
- 🔮 Wishlist
- 🔮 Admin dashboard
- 🔮 Email notifications

---

## 🆘 Still Need Help?

1. **Check Documentation**
   - `README.md` - Overview
   - `IMPLEMENTATION_STATUS.md` - What's done
   - `CSS_COMPONENTS.md` - Styling guide
   - `DESIGN_SYSTEM.md` - Design tokens

2. **Check Console Errors** (F12)
   - Shows what's wrong
   - Often has solutions

3. **Check Terminal Output**
   - Backend terminal shows request logs
   - Look for error messages

4. **Test API Directly**
   - Use curl or Postman
   - Isolate frontend vs backend issues

5. **Review Troubleshooting Section**
   - Common problems & solutions above

---

## 🎉 You're All Set!

Your AI-powered e-commerce recommendation system is ready to explore. Start with searching for a product and comparing prices across websites!

**Quick Start Command:**
```bash
# Terminal 1
cd d:\recommendation system\backend && python app.py

# Terminal 2 (new)
cd d:\recommendation system\frontend && npm start

# Then visit: http://localhost:3000
```

Happy Shopping! 🛍️
