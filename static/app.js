// ========================================
// API CONFIGURATION
// ========================================

const API_BASE_URL = 'http://127.0.0.1:8000/api';

// API Endpoints
const API_ENDPOINTS = {
    menu: `${API_BASE_URL}/menu/items/`,
    reviews: `${API_BASE_URL}/reviews/`,
    inventory: `${API_BASE_URL}/inventory/`,
    orders: `${API_BASE_URL}/orders/orders/`,
    customers: `${API_BASE_URL}/orders/customers/`,
};

// ========================================
// DATA STORAGE AND STATE MANAGEMENT
// ========================================

// Sample menu items (fallback when API is unavailable)
let menuItems = [
    {
        id: 1,
        name: "Grilled Salmon",
        category: "main",
        price: 1200,
        description: "Fresh Atlantic salmon grilled to perfection with lemon butter sauce, served with roasted vegetables",
        stock: 15,
        image: "https://images.unsplash.com/photo-1467003909585-2f8a72700288?w=400&h=300&fit=crop"
    },
    {
        id: 2,
        name: "Beef Burger Deluxe",
        category: "main",
        price: 850,
        description: "Premium beef patty with aged cheddar, crispy bacon, caramelized onions, and special sauce",
        stock: 25,
        image: "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=400&h=300&fit=crop"
    },
    {
        id: 3,
        name: "Caesar Salad",
        category: "appetizers",
        price: 450,
        description: "Crisp romaine lettuce, parmesan cheese, croutons, and classic Caesar dressing",
        stock: 30,
        image: "https://images.unsplash.com/photo-1546793665-c74683f339c1?w=400&h=300&fit=crop"
    },
    {
        id: 4,
        name: "Margherita Pizza",
        category: "main",
        price: 950,
        description: "Traditional Italian pizza with fresh mozzarella, tomatoes, and basil on thin crust",
        stock: 20,
        image: "https://images.unsplash.com/photo-1574071318508-1cdbab80d002?w=400&h=300&fit=crop"
    },
    {
        id: 5,
        name: "Chicken Wings",
        category: "appetizers",
        price: 550,
        description: "Crispy buffalo wings with blue cheese dip and celery sticks",
        stock: 8,
        image: "https://images.unsplash.com/photo-1608039755401-742074f0548d?w=400&h=300&fit=crop"
    },
    {
        id: 6,
        name: "Chocolate Lava Cake",
        category: "desserts",
        price: 400,
        description: "Warm chocolate cake with molten center, served with vanilla ice cream",
        stock: 0,
        image: "https://images.unsplash.com/photo-1624353365286-3f8d62daad51?w=400&h=300&fit=crop"
    },
    {
        id: 7,
        name: "Tiramisu",
        category: "desserts",
        price: 450,
        description: "Classic Italian dessert with espresso-soaked ladyfingers and mascarpone cream",
        stock: 12,
        image: "https://images.unsplash.com/photo-1571877227200-a0d98ea607e9?w=400&h=300&fit=crop"
    },
    {
        id: 8,
        name: "Fresh Smoothie",
        category: "drinks",
        price: 350,
        description: "Tropical fruit smoothie with mango, pineapple, and passion fruit",
        stock: 40,
        image: "https://images.unsplash.com/photo-1505252585461-04db1eb84625?w=400&h=300&fit=crop"
    },
    {
        id: 9,
        name: "Espresso",
        category: "drinks",
        price: 200,
        description: "Rich Italian espresso made from premium Arabica beans",
        stock: 50,
        image: "https://images.unsplash.com/photo-1510591509098-f4fdc6d0ff04?w=400&h=300&fit=crop"
    },
    {
        id: 10,
        name: "Pasta Carbonara",
        category: "main",
        price: 750,
        description: "Creamy pasta with pancetta, egg, parmesan, and black pepper",
        stock: 18,
        image: "https://images.unsplash.com/photo-1612874742237-6526221588e3?w=400&h=300&fit=crop"
    }
];

// Sample reviews
let reviews = [
    {
        id: 1,
        name: "Sarah Johnson",
        rating: 5,
        comment: "Absolutely amazing food! The salmon was cooked to perfection and the service was exceptional.",
        date: "2026-01-05"
    },
    {
        id: 2,
        name: "Michael Chen",
        rating: 4,
        comment: "Great atmosphere and delicious food. The burger was fantastic, will definitely come back!",
        date: "2026-01-08"
    },
    {
        id: 3,
        name: "Emma Wilson",
        rating: 5,
        comment: "Best Italian restaurant in town! The tiramisu is to die for. Highly recommended!",
        date: "2026-01-09"
    },
    {
        id: 4,
        name: "David Brown",
        rating: 4,
        comment: "Fresh ingredients and creative menu. The online ordering system made it so convenient!",
        date: "2026-01-10"
    }
];

// Sample inventory
let inventory = [
    {
        id: 1,
        name: "Tomatoes",
        category: "vegetables",
        quantity: 45,
        unit: "kg",
        minLevel: 20
    },
    {
        id: 2,
        name: "Chicken Breast",
        category: "meat",
        quantity: 15,
        unit: "kg",
        minLevel: 20
    },
    {
        id: 3,
        name: "Mozzarella Cheese",
        category: "dairy",
        quantity: 8,
        unit: "kg",
        minLevel: 10
    },
    {
        id: 4,
        name: "Olive Oil",
        category: "others",
        quantity: 25,
        unit: "liters",
        minLevel: 10
    },
    {
        id: 5,
        name: "Fresh Salmon",
        category: "meat",
        quantity: 12,
        unit: "kg",
        minLevel: 15
    },
    {
        id: 6,
        name: "Pasta",
        category: "grains",
        quantity: 0,
        unit: "kg",
        minLevel: 15
    }
];

// Orders storage
let orders = [];

// Cart state
let cart = [];

// Current filter
let currentFilter = 'all';

// API connection status
let useAPI = false;

// ========================================
// API HELPER FUNCTIONS
// ========================================

// Get CSRF token from cookie
function getCSRFToken() {
    const name = 'csrftoken';
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

async function fetchAPI(endpoint, options = {}) {
    try {
        const headers = {
            'Content-Type': 'application/json',
            ...options.headers,
        };

        // Add CSRF token for unsafe methods
        const method = options.method || 'GET';
        if (['POST', 'PUT', 'PATCH', 'DELETE'].includes(method.toUpperCase())) {
            const csrfToken = getCSRFToken();
            if (csrfToken) {
                headers['X-CSRFToken'] = csrfToken;
            }
        }

        const response = await fetch(endpoint, {
            ...options,
            headers,
            credentials: 'same-origin', // Include cookies in the request
        });

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        return await response.json();
    } catch (error) {
        console.warn('API request failed:', error.message);
        throw error;
    }
}

async function checkAPIConnection() {
    try {
        await fetch(API_ENDPOINTS.menu, { method: 'HEAD' });
        useAPI = true;
        console.log('✅ Connected to Django Backend API');
        return true;
    } catch (error) {
        useAPI = false;
        console.log('📦 Using Local Storage (Backend not available)');
        return false;
    }
}

// ========================================
// DATA FETCHING FUNCTIONS
// ========================================

async function fetchMenuItems() {
    if (!useAPI) return;

    try {
        const data = await fetchAPI(API_ENDPOINTS.menu);
        // Handle paginated response
        const items = data.results || data;
        menuItems = items.map(item => ({
            id: item.id,
            name: item.name,
            category: item.category,
            price: parseFloat(item.price),
            description: item.description,
            stock: item.stock,
            image: item.image_url || item.image || 'https://images.unsplash.com/photo-1546069901-ba9599a7e63c?w=400&h=300&fit=crop'
        }));
        renderMenu();
    } catch (error) {
        console.warn('Failed to fetch menu items:', error);
    }
}

async function fetchReviews() {
    if (!useAPI) return;

    try {
        const data = await fetchAPI(API_ENDPOINTS.reviews);
        const items = data.results || data;
        reviews = items.map(item => ({
            id: item.id,
            name: item.customer_name,
            rating: item.rating,
            comment: item.comment,
            date: item.created_at ? item.created_at.split('T')[0] : new Date().toISOString().split('T')[0]
        }));
        renderReviews();
    } catch (error) {
        console.warn('Failed to fetch reviews:', error);
    }
}

async function fetchInventory() {
    if (!useAPI) return;

    try {
        const data = await fetchAPI(API_ENDPOINTS.inventory);
        const items = data.results || data;
        inventory = items.map(item => ({
            id: item.id,
            name: item.name,
            category: item.category,
            quantity: parseFloat(item.quantity),
            unit: item.unit,
            minLevel: parseFloat(item.min_level)
        }));
        renderInventory();
    } catch (error) {
        console.warn('Failed to fetch inventory:', error);
    }
}

async function fetchOrders() {
    if (!useAPI) return;

    try {
        const data = await fetchAPI(API_ENDPOINTS.orders);
        orders = data.results || data;
    } catch (error) {
        console.warn('Failed to fetch orders:', error);
    }
}

// ========================================
// INITIALIZATION
// ========================================

document.addEventListener('DOMContentLoaded', async () => {
    // Check API connection
    await checkAPIConnection();

    if (useAPI) {
        // Fetch data from API
        await Promise.all([
            fetchMenuItems(),
            fetchReviews(),
            fetchInventory(),
            fetchOrders()
        ]);
    } else {
        // Load data from localStorage if available
        loadFromStorage();
    }

    // Initialize all sections
    renderMenu();
    renderReviews();
    renderInventory();
    renderCart();

    // Setup event listeners
    setupEventListeners();

    // Setup navigation
    setupNavigation();

    // Setup star rating
    setupStarRating();
});

// ========================================
// LOCAL STORAGE
// ========================================

function saveToStorage() {
    localStorage.setItem('menuItems', JSON.stringify(menuItems));
    localStorage.setItem('reviews', JSON.stringify(reviews));
    localStorage.setItem('inventory', JSON.stringify(inventory));
    localStorage.setItem('orders', JSON.stringify(orders));
    localStorage.setItem('cart', JSON.stringify(cart));
}

function loadFromStorage() {
    const savedMenu = localStorage.getItem('menuItems');
    const savedReviews = localStorage.getItem('reviews');
    const savedInventory = localStorage.getItem('inventory');
    const savedOrders = localStorage.getItem('orders');
    const savedCart = localStorage.getItem('cart');

    if (savedMenu) menuItems = JSON.parse(savedMenu);
    if (savedReviews) reviews = JSON.parse(savedReviews);
    if (savedInventory) inventory = JSON.parse(savedInventory);
    if (savedOrders) orders = JSON.parse(savedOrders);
    if (savedCart) cart = JSON.parse(savedCart);
}

// ========================================
// NAVIGATION
// ========================================

function setupNavigation() {
    // Smooth scroll for navigation links
    document.querySelectorAll('.nav-link').forEach(link => {
        link.addEventListener('click', (e) => {
            const href = link.getAttribute('href');
            // Only intercept links that start with # (anchor links)
            if (href && href.startsWith('#')) {
                e.preventDefault();
                const targetId = href.substring(1);
                showSection(targetId);
            }
        });
    });

    // Navbar scroll effect
    window.addEventListener('scroll', () => {
        const navbar = document.getElementById('navbar');
        if (window.scrollY > 50) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
    });
}

function showSection(sectionId) {
    const section = document.getElementById(sectionId);
    if (section) {
        section.scrollIntoView({ behavior: 'smooth', block: 'start' });

        // Update active nav link
        document.querySelectorAll('.nav-link').forEach(link => {
            link.classList.remove('active');
            if (link.getAttribute('href') === `#${sectionId}`) {
                link.classList.add('active');
            }
        });
    }
}

// ========================================
// MENU SECTION
// ========================================

function renderMenu() {
    const menuGrid = document.getElementById('menuGrid');
    const filteredItems = currentFilter === 'all'
        ? menuItems
        : menuItems.filter(item => item.category === currentFilter);

    menuGrid.innerHTML = filteredItems.map(item => {
        const stockStatus = getStockStatus(item.stock);
        return `
            <div class="menu-item fade-in" data-category="${item.category}">
                <img src="${item.image}" alt="${item.name}" class="menu-item-image">
                <div class="menu-item-content">
                    <div class="menu-item-header">
                        <h3 class="menu-item-name">${item.name}</h3>
                        <span class="menu-item-price">KSh ${item.price}</span>
                    </div>
                    <span class="menu-item-category">${formatCategory(item.category)}</span>
                    <p class="menu-item-description">${item.description}</p>
                    <div class="menu-item-footer">
                        <span class="stock-badge ${stockStatus.class}">${stockStatus.text}</span>
                        <button 
                            class="btn-add-cart" 
                            onclick="addToCart(${item.id})"
                            ${item.stock === 0 ? 'disabled' : ''}>
                            ${item.stock === 0 ? 'Out of Stock' : 'Add to Cart'}
                        </button>
                    </div>
                </div>
            </div>
        `;
    }).join('');
}

function filterMenu(category) {
    currentFilter = category;

    // Update active button
    document.querySelectorAll('.category-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    event.target.classList.add('active');

    // Re-render menu
    renderMenu();
}

function getStockStatus(stock) {
    if (stock === 0) {
        return { class: 'out-of-stock', text: 'Out of Stock' };
    } else if (stock < 10) {
        return { class: 'low-stock', text: `Only ${stock} left` };
    } else {
        return { class: 'in-stock', text: 'In Stock' };
    }
}

function formatCategory(category) {
    return category.charAt(0).toUpperCase() + category.slice(1);
}

// ========================================
// CART FUNCTIONALITY
// ========================================

function addToCart(itemId) {
    const item = menuItems.find(i => i.id === itemId);
    if (!item || item.stock === 0) return;

    const existingItem = cart.find(i => i.id === itemId);

    if (existingItem) {
        if (existingItem.quantity < item.stock) {
            existingItem.quantity++;
            showToast('Item quantity updated!', 'success');
        } else {
            showToast('Not enough stock available!', 'error');
            return;
        }
    } else {
        cart.push({
            id: item.id,
            name: item.name,
            price: item.price,
            image: item.image,
            quantity: 1,
            maxStock: item.stock
        });
        showToast('Item added to cart!', 'success');
    }

    renderCart();
    saveToStorage();
}

function removeFromCart(itemId) {
    cart = cart.filter(item => item.id !== itemId);
    renderCart();
    saveToStorage();
    showToast('Item removed from cart', 'success');
}

function updateQuantity(itemId, change) {
    const item = cart.find(i => i.id === itemId);
    if (!item) return;

    const newQuantity = item.quantity + change;

    if (newQuantity <= 0) {
        removeFromCart(itemId);
        return;
    }

    if (newQuantity > item.maxStock) {
        showToast('Not enough stock available!', 'error');
        return;
    }

    item.quantity = newQuantity;
    renderCart();
    saveToStorage();
}

function renderCart() {
    const cartItems = document.getElementById('cartItems');
    const cartCount = document.getElementById('cartCount');
    const cartSummary = document.getElementById('cartSummary');

    cartCount.textContent = `${cart.length} item${cart.length !== 1 ? 's' : ''}`;

    if (cart.length === 0) {
        cartItems.innerHTML = `
            <div class="empty-cart">
                <span class="empty-cart-icon">🛒</span>
                <p>Your cart is empty</p>
                <button class="btn-secondary" onclick="showSection('menu')">Browse Menu</button>
            </div>
        `;
        cartSummary.style.display = 'none';
    } else {
        cartItems.innerHTML = cart.map(item => `
            <div class="cart-item">
                <img src="${item.image}" alt="${item.name}" class="cart-item-image">
                <div class="cart-item-details">
                    <div class="cart-item-name">${item.name}</div>
                    <div class="cart-item-price">KSh ${item.price}</div>
                    <div class="cart-item-controls">
                        <button class="quantity-btn" onclick="updateQuantity(${item.id}, -1)">-</button>
                        <span class="quantity">${item.quantity}</span>
                        <button class="quantity-btn" onclick="updateQuantity(${item.id}, 1)">+</button>
                    </div>
                </div>
                <button class="remove-item" onclick="removeFromCart(${item.id})">×</button>
            </div>
        `).join('');

        // Calculate totals
        const subtotal = cart.reduce((sum, item) => sum + (item.price * item.quantity), 0);
        const deliveryFee = 200;
        const total = subtotal + deliveryFee;

        document.getElementById('subtotal').textContent = `KSh ${subtotal}`;
        document.getElementById('deliveryFee').textContent = `KSh ${deliveryFee}`;
        document.getElementById('total').textContent = `KSh ${total}`;

        cartSummary.style.display = 'block';
    }
}

// ========================================
// ORDER SUBMISSION
// ========================================

async function submitOrder() {
    const form = document.getElementById('orderForm');

    if (!form.checkValidity()) {
        form.reportValidity();
        return;
    }

    if (cart.length === 0) {
        showToast('Your cart is empty!', 'error');
        return;
    }

    const orderData = {
        customer_name: document.getElementById('customerName').value,
        customer_phone: document.getElementById('customerPhone').value,
        customer_email: document.getElementById('customerEmail').value,
        customer_address: document.getElementById('deliveryAddress').value,
        notes: document.getElementById('orderNotes').value,
        delivery_fee: 200,
        items: cart.map(item => ({
            menu_item: item.id,
            quantity: item.quantity
        }))
    };

    if (useAPI) {
        try {
            const response = await fetchAPI(API_ENDPOINTS.orders, {
                method: 'POST',
                body: JSON.stringify(orderData)
            });

            showToast(`Order #${response.id} placed successfully! Total: KSh ${response.total}`, 'success');

            // Refresh menu to get updated stock
            await fetchMenuItems();

        } catch (error) {
            console.error('Failed to submit order:', error);
            showToast('Failed to submit order. Please try again.', 'error');
            return;
        }
    } else {
        // Local storage mode
        const localOrder = {
            id: orders.length + 1,
            customer: {
                name: orderData.customer_name,
                phone: orderData.customer_phone,
                email: orderData.customer_email,
                address: orderData.customer_address
            },
            items: [...cart],
            notes: orderData.notes,
            subtotal: cart.reduce((sum, item) => sum + (item.price * item.quantity), 0),
            deliveryFee: 200,
            total: cart.reduce((sum, item) => sum + (item.price * item.quantity), 0) + 200,
            date: new Date().toISOString(),
            status: 'pending'
        };

        // Update menu item stock
        cart.forEach(cartItem => {
            const menuItem = menuItems.find(m => m.id === cartItem.id);
            if (menuItem) {
                menuItem.stock -= cartItem.quantity;
            }
        });

        orders.push(localOrder);
        showToast(`Order #${localOrder.id} placed successfully! Total: KSh ${localOrder.total}`, 'success');
        renderMenu();
    }

    // Clear cart and form
    cart = [];
    form.reset();

    // Update displays
    renderCart();
    saveToStorage();

    // Log order for record keeping
    console.log('Order submitted:', orderData);
}

// ========================================
// REVIEWS SECTION
// ========================================

function setupStarRating() {
    const stars = document.querySelectorAll('.star');
    const ratingInput = document.getElementById('reviewRating');

    stars.forEach(star => {
        star.addEventListener('click', () => {
            const rating = parseInt(star.dataset.rating);
            ratingInput.value = rating;

            stars.forEach((s, index) => {
                if (index < rating) {
                    s.classList.add('active');
                    s.textContent = '★';
                } else {
                    s.classList.remove('active');
                    s.textContent = '☆';
                }
            });
        });

        star.addEventListener('mouseenter', () => {
            const rating = parseInt(star.dataset.rating);
            stars.forEach((s, index) => {
                if (index < rating) {
                    s.textContent = '★';
                } else {
                    s.textContent = '☆';
                }
            });
        });
    });

    document.querySelector('.star-rating').addEventListener('mouseleave', () => {
        const currentRating = parseInt(ratingInput.value);
        stars.forEach((s, index) => {
            if (index < currentRating) {
                s.textContent = '★';
            } else {
                s.textContent = '☆';
            }
        });
    });
}

function renderReviews() {
    const reviewsGrid = document.getElementById('reviewsGrid');

    reviewsGrid.innerHTML = reviews.slice().reverse().map(review => `
        <div class="review-card fade-in">
            <div class="review-header">
                <div class="review-author">${review.name}</div>
                <div class="review-rating">${'★'.repeat(review.rating)}${'☆'.repeat(5 - review.rating)}</div>
            </div>
            <div class="review-date">${formatDate(review.date)}</div>
            <p class="review-comment">${review.comment}</p>
        </div>
    `).join('');
}

function formatDate(dateString) {
    const date = new Date(dateString);
    const options = { year: 'numeric', month: 'long', day: 'numeric' };
    return date.toLocaleDateString('en-US', options);
}

// ========================================
// INVENTORY SECTION
// ========================================

function toggleInventoryForm() {
    const formContainer = document.getElementById('inventoryFormContainer');
    formContainer.style.display = formContainer.style.display === 'none' ? 'block' : 'none';
}

function renderInventory() {
    const inventoryGrid = document.getElementById('inventoryGrid');

    inventoryGrid.innerHTML = inventory.map(item => {
        const isLowStock = item.quantity > 0 && item.quantity <= item.minLevel;
        const isOutOfStock = item.quantity === 0;
        const statusClass = isOutOfStock ? 'out-of-stock' : (isLowStock ? 'low-stock' : '');

        return `
            <div class="inventory-card ${statusClass} fade-in">
                <div class="inventory-header">
                    <div class="inventory-name">${item.name}</div>
                    <span class="inventory-category">${formatCategory(item.category)}</span>
                </div>
                <div class="inventory-quantity">${item.quantity} ${item.unit}</div>
                <div style="color: var(--text-secondary); font-size: 0.875rem;">
                    Min Level: ${item.minLevel} ${item.unit}
                </div>
                ${isOutOfStock ? `
                    <div class="inventory-alert">
                        ⚠️ Out of stock - Reorder needed!
                    </div>
                ` : isLowStock ? `
                    <div class="inventory-alert">
                        ⚠️ Low stock - Reorder soon!
                    </div>
                ` : ''}
                <div class="inventory-actions">
                    <button class="btn-icon" onclick="updateInventory(${item.id}, 5)" title="Add 5">+5</button>
                    <button class="btn-icon" onclick="updateInventory(${item.id}, -5)" title="Remove 5">-5</button>
                    <button class="btn-icon" onclick="deleteInventoryItem(${item.id})" title="Delete">🗑️</button>
                </div>
            </div>
        `;
    }).join('');
}

async function updateInventory(itemId, change) {
    const item = inventory.find(i => i.id === itemId);
    if (!item) return;

    const newQuantity = item.quantity + change;

    if (newQuantity < 0) {
        showToast('Quantity cannot be negative!', 'error');
        return;
    }

    if (useAPI) {
        try {
            await fetchAPI(`${API_ENDPOINTS.inventory}${itemId}/update_quantity/`, {
                method: 'POST',
                body: JSON.stringify({
                    amount: Math.abs(change),
                    action: change > 0 ? 'add' : 'remove'
                })
            });
            await fetchInventory();
            showToast('Inventory updated!', 'success');
        } catch (error) {
            console.error('Failed to update inventory:', error);
            showToast('Failed to update inventory', 'error');
        }
    } else {
        item.quantity = newQuantity;
        renderInventory();
        saveToStorage();
        showToast('Inventory updated!', 'success');
    }
}

async function deleteInventoryItem(itemId) {
    if (!confirm('Are you sure you want to delete this inventory item?')) return;

    if (useAPI) {
        try {
            await fetch(`${API_ENDPOINTS.inventory}${itemId}/`, {
                method: 'DELETE'
            });
            await fetchInventory();
            showToast('Inventory item deleted!', 'success');
        } catch (error) {
            console.error('Failed to delete inventory item:', error);
            showToast('Failed to delete item', 'error');
        }
    } else {
        inventory = inventory.filter(item => item.id !== itemId);
        renderInventory();
        saveToStorage();
        showToast('Inventory item deleted!', 'success');
    }
}

// ========================================
// EVENT LISTENERS
// ========================================

function setupEventListeners() {
    // Review form submission
    const reviewForm = document.getElementById('reviewForm');
    reviewForm.addEventListener('submit', async (e) => {
        e.preventDefault();

        const rating = parseInt(document.getElementById('reviewRating').value);

        if (rating === 0) {
            showToast('Please select a rating!', 'error');
            return;
        }

        const reviewData = {
            customer_name: document.getElementById('reviewName').value,
            rating: rating,
            comment: document.getElementById('reviewComment').value
        };

        if (useAPI) {
            try {
                await fetchAPI(API_ENDPOINTS.reviews, {
                    method: 'POST',
                    body: JSON.stringify(reviewData)
                });
                await fetchReviews();
                showToast('Thank you for your review!', 'success');
            } catch (error) {
                console.error('Failed to submit review:', error);
                showToast('Failed to submit review', 'error');
                return;
            }
        } else {
            const newReview = {
                id: reviews.length + 1,
                name: reviewData.customer_name,
                rating: reviewData.rating,
                comment: reviewData.comment,
                date: new Date().toISOString().split('T')[0]
            };

            reviews.push(newReview);
            renderReviews();
            saveToStorage();
            showToast('Thank you for your review!', 'success');
        }

        // Reset form
        reviewForm.reset();
        document.getElementById('reviewRating').value = '0';
        document.querySelectorAll('.star').forEach(star => {
            star.classList.remove('active');
            star.textContent = '☆';
        });
    });

    // Inventory form submission
    const inventoryForm = document.getElementById('inventoryForm');
    inventoryForm.addEventListener('submit', async (e) => {
        e.preventDefault();

        const itemData = {
            name: document.getElementById('itemName').value,
            category: document.getElementById('itemCategory').value,
            quantity: parseFloat(document.getElementById('itemQuantity').value),
            unit: document.getElementById('itemUnit').value,
            min_level: parseFloat(document.getElementById('itemMinLevel').value)
        };

        if (useAPI) {
            try {
                await fetchAPI(API_ENDPOINTS.inventory, {
                    method: 'POST',
                    body: JSON.stringify(itemData)
                });
                await fetchInventory();
                showToast('Inventory item added!', 'success');
            } catch (error) {
                console.error('Failed to add inventory item:', error);
                showToast('Failed to add item', 'error');
                return;
            }
        } else {
            const newItem = {
                id: inventory.length + 1,
                name: itemData.name,
                category: itemData.category,
                quantity: itemData.quantity,
                unit: itemData.unit,
                minLevel: itemData.min_level
            };

            inventory.push(newItem);
            renderInventory();
            saveToStorage();
            showToast('Inventory item added!', 'success');
        }

        inventoryForm.reset();
        toggleInventoryForm();
    });
}

// ========================================
// TOAST NOTIFICATIONS
// ========================================

function showToast(message, type = 'success') {
    const toast = document.getElementById('toast');
    toast.textContent = message;
    toast.className = `toast ${type} show`;

    setTimeout(() => {
        toast.classList.remove('show');
    }, 3000);
}

// ========================================
// UTILITY FUNCTIONS
// ========================================

// Get all orders (for record keeping)
function getAllOrders() {
    return orders;
}

// Get inventory alerts
function getInventoryAlerts() {
    return inventory.filter(item => item.quantity <= item.minLevel);
}

// Export data for backup
function exportData() {
    const data = {
        menuItems,
        reviews,
        inventory,
        orders,
        exportDate: new Date().toISOString()
    };

    console.log('Exported Data:', data);
    return data;
}

// Sync data from API
async function syncData() {
    if (!useAPI) {
        showToast('Backend not connected. Using local storage.', 'error');
        return;
    }

    try {
        await Promise.all([
            fetchMenuItems(),
            fetchReviews(),
            fetchInventory(),
            fetchOrders()
        ]);
        showToast('Data synced successfully!', 'success');
    } catch (error) {
        showToast('Failed to sync data', 'error');
    }
}

// Console helper to view orders
console.log('🍽️ Savory Haven Restaurant Management System Loaded!');
console.log('Use getAllOrders() to view all order records');
console.log('Use getInventoryAlerts() to view low stock items');
console.log('Use exportData() to export all data');
console.log('Use syncData() to refresh data from API');
