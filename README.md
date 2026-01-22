# 🍽️ Savory Haven - Restaurant Management System

## Overview
A comprehensive, modern restaurant management system with a premium design that handles all aspects of restaurant operations.

## ✨ Features

### 1. **Menu Display** 📋
- Beautiful, responsive grid layout showcasing menu items
- Categories: Appetizers, Main Course, Desserts, Drinks
- Each item displays:
  - High-quality images
  - Name and description
  - Price
  - Stock availability status
  - Category badge
- Filter menu by category
- Real-time stock status indicators (In Stock, Low Stock, Out of Stock)

### 2. **Online Ordering System** 🛒
- **Customer Information Form:**
  - Full name
  - Phone number
  - Email address
  - Delivery address
  - Special instructions/dietary requirements

- **Shopping Cart:**
  - Add items to cart with one click
  - Adjust quantities (+/-)
  - Remove items
  - Real-time price calculation
  - Delivery fee included
  - Order summary with subtotal and total

- **Order Processing:**
  - Form validation
  - Automatic stock reduction
  - Order confirmation with order number
  - Order record keeping with timestamps
  - Customer details storage

### 3. **Order Records** 📊
- Complete order history stored locally
- Each order contains:
  - Unique order ID
  - Customer details
  - Ordered items with quantities
  - Subtotal, delivery fee, and total
  - Order date and timestamp
  - Order status
  - Special instructions
- Access all orders via browser console: `getAllOrders()`

### 4. **Customer Reviews & Feedback** ⭐
- **Submit Reviews:**
  - Customer name
  - 5-star rating system with interactive stars
  - Written comments/feedback
  - Automatic timestamp

- **Display Reviews:**
  - Beautiful card layout
  - Shows rating, customer name, date, and comment
  - Most recent reviews first
  - Persistent storage

### 5. **Inventory Management** 📦
- **Add New Items:**
  - Item name
  - Category (Vegetables, Meat & Poultry, Dairy, Grains, Spices, Beverages, Others)
  - Quantity
  - Unit of measurement
  - Minimum level alert threshold

- **Inventory Display:**
  - Grid view of all inventory items
  - Current quantity and unit
  - Category badges
  - Stock status indicators
  - Low stock warnings (orange)
  - Out of stock alerts (red)

- **Inventory Operations:**
  - Quick add/remove quantity (+5/-5 buttons)
  - Delete items
  - Real-time stock tracking
  - Automatic alerts when stock falls below minimum level
- Access inventory alerts: `getInventoryAlerts()`

## 🎨 Design Features

### Premium Aesthetics
- Modern dark theme with vibrant accent colors
- Gradient backgrounds and glassmorphism effects
- Custom color palette with HSL colors for harmony
- Premium typography (Playfair Display + Inter fonts)
- Smooth animations and micro-interactions
- Responsive hover effects
- Floating animations on logo

### User Experience
- Smooth scroll navigation
- Sticky navigation bar with blur effect
- Toast notifications for user actions
- Loading animations
- Empty state designs
- Form validation feedback
- Interactive elements with visual feedback

### Responsive Design
- Mobile-first approach
- Adapts to all screen sizes
- Grid layouts that adjust automatically
- Touch-friendly interface

## 🚀 How to Use

### Getting Started
1. Open `index.html` in your web browser
2. The system will automatically load sample data
3. All data is saved to browser localStorage

### Navigation
- Click navigation links to jump to sections
- Smooth scroll to each section
- Active section highlighted in navbar

### Ordering Process
1. Browse the menu
2. Click "Add to Cart" on items you want
3. Navigate to "Order Now" section
4. Fill in your details
5. Review your cart
6. Click "Place Order"
7. Order confirmation with order number

### Managing Inventory
1. Go to Inventory section
2. Click "+ Add New Item"
3. Fill in item details
4. Submit form
5. Use +5/-5 buttons to adjust quantities
6. Monitor low stock warnings

### Leaving Reviews
1. Go to Reviews section
2. Enter your name
3. Click stars to rate (1-5)
4. Write your comment
5. Submit review

## 💾 Data Management

### Local Storage
All data is automatically saved to your browser's localStorage:
- Menu items (with stock levels)
- Customer reviews
- Inventory items
- Order records
- Shopping cart

### Data Persistence
- Data persists between browser sessions
- Refresh page without losing data
- Clear browser data to reset

### Developer Tools
Open browser console and use these commands:

```javascript
// View all orders
getAllOrders()

// Check low stock items
getInventoryAlerts()

// Export all data
exportData()
```

## 📱 Sections Breakdown

### Home (Hero)
- Eye-catching hero section
- Call-to-action buttons
- Animated scroll indicator

### Menu
- Filter by category
- Add items to cart
- View stock availability
- Product images and descriptions

### Order Now
- Customer information form
- Live shopping cart
- Order summary
- Checkout button

### Reviews
- Submit new reviews
- View all customer feedback
- Star ratings
- Timestamp display

### Inventory
- Add new inventory items
- Monitor stock levels
- Receive low stock alerts
- Quick stock adjustments

## 🎯 Key Statistics

**Sample Data Included:**
- 10 Menu Items
- 4 Customer Reviews
- 6 Inventory Items
- Full categorization
- Various stock levels for demonstration

## 🔧 Technical Stack

- **HTML5** - Semantic markup, SEO optimized
- **CSS3** - Custom properties, animations, responsive design
- **Vanilla JavaScript** - No frameworks, pure JS
- **LocalStorage API** - Data persistence
- **Google Fonts** - Premium typography

## 📊 Business Features

### Order Tracking
- Automatic order numbering
- Complete order history
- Customer contact information
- Delivery details

### Stock Management
- Real-time stock updates
- Automatic deduction on orders
- Low stock warnings
- Out of stock prevention

### Customer Engagement
- Easy review submission
- Rating system
- Feedback collection
- Service improvement insights

## 🌟 Best Practices Implemented

### SEO
- Proper meta tags
- Semantic HTML5 elements
- Descriptive title and description
- Unique IDs for elements

### Accessibility
- Keyboard navigation
- Focus states
- ARIA labels where needed
- Sufficient color contrast

### Performance
- Optimized images from CDN
- Minimal dependencies
- Efficient DOM manipulation
- CSS animations (GPU accelerated)

## 📞 Support

For any issues or questions:
- Email: info@savoryhaven.com
- Phone: +254 123 456 789
- Location: Nairobi, Kenya

## 🎉 Getting Started Right Away

Simply double-click on `index.html` to open in your default browser, or right-click and choose your preferred browser!

---

**Built with ❤️ for efficient restaurant management**
