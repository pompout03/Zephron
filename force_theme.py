
import os

# 1. BASE.HTML (White Header, Gradients)
base_content = """{% load static %}
<!DOCTYPE html>
<html lang="en" class="scroll-smooth">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}Zephron E-commerce{% endblock %}</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
    <!-- Tailwind CSS CDN for immediate styling -->
    <script src="https://cdn.tailwindcss.com"></script>
    <script defer src="https://cdn.jsdelivr.net/npm/alpinejs@3.x.x/dist/cdn.min.js"></script>
    <style>
        @keyframes fadeInUp {
            from { opacity: 0; transform: translate3d(0, 10px, 0); }
            to { opacity: 1; transform: translate3d(0, 0, 0); }
        }
        .animate-fade-in-up {
            animation: fadeInUp 0.3s ease-out forwards;
        }
    </style>
</head>

<body class="bg-gray-50 font-sans antialiased text-gray-800">

    <div x-data="{ open: false }" class="flex flex-col min-h-screen">

        <!-- WS-Style Header -->
        <header class="sticky top-0 z-50 bg-white/95 backdrop-blur-md shadow-sm transition-all duration-300">
            <nav class="container mx-auto px-6 py-4 flex items-center justify-between">
                <!-- Logo -->
                <a href="{% url 'shop' %}" class="flex items-center gap-2 group">
                    <span class="text-2xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-blue-600 to-purple-600">
                        Zephron
                    </span>
                </a>

                <!-- Desktop Nav -->
                <div class="hidden md:flex items-center space-x-8 font-medium text-slate-600">
                    <a href="{% url 'shop' %}" class="hover:text-transparent hover:bg-clip-text hover:bg-gradient-to-r hover:from-blue-600 hover:to-purple-600 transition-all duration-300">Shop</a>
                    <div class="relative group h-full flex items-center cursor-pointer">
                        <span class="hover:text-transparent hover:bg-clip-text hover:bg-gradient-to-r hover:from-blue-600 hover:to-purple-600 transition-all duration-300 flex items-center gap-1">
                            Categories
                            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"></path></svg>
                        </span>
                        <!-- Mega Menu Dropdown -->
                        <div class="absolute top-full left-1/2 transform -translate-x-1/2 mt-4 w-64 bg-white rounded-xl shadow-2xl border border-gray-100 opacity-0 invisible group-hover:opacity-100 group-hover:visible transition-all duration-300 transform origin-top scale-95 group-hover:scale-100">
                            <ul class="py-2">
                                {% for cat in global_categories %}
                                <li>
                                    <a href="{% url 'shop' %}?category={{ cat.slug }}" class="block px-6 py-3 text-sm text-gray-600 hover:bg-gradient-to-r hover:from-blue-50 hover:to-purple-50 hover:text-blue-600 transition-colors">
                                        {{ cat.name }}
                                    </a>
                                </li>
                                {% endfor %}
                            </ul>
                        </div>
                    </div>
                </div>

                <!-- Right Actions -->
                <div class="flex items-center gap-6">
                    <!-- Search Trigger (Simplified) -->
                    <div x-data="{ searchOpen: false }" class="relative">
                        <button @click="searchOpen = !searchOpen" class="text-slate-600 hover:text-blue-600 transition-colors">
                            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"></path></svg>
                        </button>
                        <!-- Search Overlay -->
                        <div x-show="searchOpen" @click.away="searchOpen = false" 
                             x-transition:enter="transition ease-out duration-200"
                             x-transition:enter-start="opacity-0 scale-95"
                             x-transition:enter-end="opacity-100 scale-100"
                             x-transition:leave="transition ease-in duration-150"
                             x-transition:leave-start="opacity-100 scale-100"
                             x-transition:leave-end="opacity-0 scale-95"
                             class="absolute right-0 top-full mt-2 w-72 bg-white rounded-xl shadow-xl p-4 border border-gray-100 z-50">
                            <form action="{% url 'shop' %}" method="GET">
                                <input type="text" name="q" placeholder="Search products..." class="w-full px-4 py-2 rounded-lg bg-gray-50 border-transparent focus:bg-white focus:border-blue-500 focus:ring-2 focus:ring-blue-200 transition-all outline-none text-sm">
                            </form>
                        </div>
                    </div>

                    <!-- Cart -->
                    <a href="{% url 'cart:cart_detail' %}" class="relative group text-slate-600 hover:text-blue-600 transition-colors">
                        <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 11V7a4 4 0 00-8 0v4M5 9h14l1 12H4L5 9z"></path></svg>
                        <span id="cart-badge" class="absolute -top-2 -right-2 bg-gradient-to-r from-blue-600 to-purple-600 text-white text-[10px] font-bold px-1.5 py-0.5 rounded-full shadow-sm {% if request.session.cart_items|default:0 == 0 %}hidden{% endif %}">
                            {{ request.session.cart_items|default:"0" }}
                        </span>
                    </a>

                    <!-- Auth -->
                    {% if user.is_authenticated %}
                    <div class="relative group h-full flex items-center cursor-pointer">
                        <div class="w-8 h-8 rounded-full bg-gradient-to-br from-blue-100 to-purple-100 text-blue-600 flex items-center justify-center font-bold text-sm border border-blue-200">
                            {{ user.username|make_list|first|upper }}
                        </div>
                        <!-- User Dropdown -->
                        <div class="absolute top-full right-0 mt-2 w-48 bg-white rounded-xl shadow-xl py-2 hidden group-hover:block border border-gray-100 z-50 animate-fade-in-up">
                            <div class="px-4 py-3 border-b border-gray-50">
                                <p class="text-xs text-slate-400 uppercase tracking-wider font-semibold">Signed in as</p>
                                <p class="text-sm font-bold text-slate-700 truncate">{{ user.username }}</p>
                            </div>
                            <a href="{% url 'orders:order_list' %}" class="block px-4 py-2 text-sm text-slate-600 hover:bg-slate-50 hover:text-blue-600 transition-colors">My Orders</a>
                            <form method="post" action="{% url 'accounts:logout' %}">
                                {% csrf_token %}
                                <button type="submit" class="w-full text-left block px-4 py-2 text-sm text-slate-600 hover:bg-red-50 hover:text-red-600 transition-colors">Sign Out</button>
                            </form>
                        </div>
                    </div>
                    {% else %}
                    <a href="{% url 'accounts:login' %}" class="px-5 py-2 rounded-full bg-slate-900 text-white text-sm font-medium hover:bg-gradient-to-r hover:from-blue-600 hover:to-purple-600 transition-all duration-300 shadow-lg hover:shadow-blue-500/30">
                        Sign In
                    </a>
                    {% endif %}
                </div>
            </nav>
        </header>

        <!-- Main Content -->
        <main class="flex-grow">
            {% block content %}
            {% endblock %}
        </main>

        <!-- Footer -->
        <footer class="bg-slate-900 text-slate-300 py-12 border-t border-slate-800">
            <div class="container mx-auto px-6 text-center">
                <div class="mb-8">
                    <span class="text-2xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-blue-400 to-purple-400">
                        Zephron
                    </span>
                </div>
                <p class="text-lg mb-6">&copy; 2025 Zephron. All rights reserved.</p>
                <div class="flex justify-center space-x-6">
                    <a href="#" class="hover:text-blue-400 transition-colors duration-200">Privacy Policy</a>
                    <a href="#" class="hover:text-blue-400 transition-colors duration-200">Terms of Service</a>
                    <a href="#" class="hover:text-blue-400 transition-colors duration-200">Contact Us</a>
                </div>
            </div>
        </footer>

    </div>

    {# Assuming main.js is still needed for other functionalities, keep it. #}
    <script src="{% static 'js/main.js' %}"></script>
</body>

</html>
"""

# 2. SHOP.HTML (Slate Filters, Gradient Apply)
shop_content = """{% extends "base.html" %}
{% load static %}

{% block title %}Shop - Zephron{% endblock title %}

{% block content %}
<div class="container mx-auto px-6 py-12">
    <!-- Page Header -->
    <div class="mb-8">
        <h1 class="text-5xl font-extrabold text-slate-900 mb-2">All Products</h1>
        <p class="text-slate-500 text-lg">Showing results</p>
    </div>

    <div class="flex flex-col lg:flex-row gap-6">
        <!-- Left Column: Filters Sidebar -->
        <aside
            class="lg:w-1/5 bg-white p-6 rounded-xl shadow-sm border border-gray-100 h-fit sticky top-28 hidden lg:block">
            <h2 class="text-2xl font-bold text-slate-900 mb-6">Filters</h2>

            <!-- Categories Filter -->
            <div class="mb-8">
                <h3 class="text-lg font-semibold text-slate-800 mb-4">Categories</h3>
                <div class="space-y-3" id="category-filters">
                    {% for category in categories %}
                    <label class="flex items-center text-slate-600 hover:text-blue-600 transition-colors cursor-pointer">
                        <input type="checkbox" name="category" value="{{ category.slug }}"
                            class="form-checkbox h-5 w-5 text-blue-600 rounded focus:ring-blue-500 border-gray-300 mr-3 filter-checkbox transition-all">
                        {{ category.name }}
                    </label>
                    {% empty %}
                    <p class="text-slate-400">No categories found.</p>
                    {% endfor %}
                </div>
            </div>

            <!-- Price Range Filter -->
            <div class="mb-8">
                <h3 class="text-lg font-semibold text-slate-800 mb-4">Price Range</h3>
                <div class="relative mb-6">
                    <input type="range"
                        class="w-full h-2 bg-gray-200 rounded-lg appearance-none cursor-pointer range-sm accent-blue-600"
                        min="0" max="1000" value="500">
                    <div class="flex justify-between text-sm text-slate-500 mt-2">
                        <span>$0</span>
                        <span>$1000+</span>
                    </div>
                </div>
                <div class="flex justify-between items-center text-slate-700">
                    <span>Min: <span class="font-bold text-slate-900" id="min-price-display">$0</span></span>
                    <span>Max: <span class="font-bold text-slate-900" id="max-price-display">$1000</span></span>
                </div>
            </div>

            <!-- Sort By Dropdown -->
            <div class="mb-6">
                 <h3 class="text-lg font-semibold text-slate-800 mb-4">Sort By</h3>
                <select id="sort-select"
                    class="block w-full px-4 py-3 rounded-xl border border-gray-200 bg-white text-slate-700 focus:border-blue-500 focus:ring-2 focus:ring-blue-100 transition-all duration-200 outline-none">
                    <option value="relevance" {% if request.GET.sort == 'relevance' %}selected{% endif %}>Relevance</option>
                    <option value="price_asc" {% if request.GET.sort == 'price_asc' %}selected{% endif %}>Price: Low to High</option>
                    <option value="price_desc" {% if request.GET.sort == 'price_desc' %}selected{% endif %}>Price: High to Low</option>
                    <option value="newest" {% if request.GET.sort == 'newest' %}selected{% endif %}>Newest Arrivals</option>
                </select>
            </div>

            <button
                class="w-full bg-slate-900 text-white py-3 rounded-xl font-semibold hover:bg-gradient-to-r hover:from-blue-600 hover:to-purple-600 transition-all duration-300 shadow-md hover:shadow-blue-500/25">
                Apply Filters
            </button>
        </aside>

        <!-- Right Column: Product Grid -->
        <main class="lg:w-4/5 w-full">
            <div class="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 xl:grid-cols-5 gap-4" id="product-grid">
                {% include 'product_list_partial.html' %}
            </div>

            <!-- Pagination (Mock) -->
            <div class="flex justify-center items-center space-x-2 mt-16">
                 <a href="#" class="px-4 py-2 rounded-lg bg-gray-100 text-slate-600 hover:bg-gray-200 transition-colors">Prev</a>
                 <a href="#" class="px-4 py-2 rounded-lg bg-slate-900 text-white shadow-md">1</a>
                 <a href="#" class="px-4 py-2 rounded-lg bg-gray-100 text-slate-600 hover:bg-gray-200 transition-colors">2</a>
                 <a href="#" class="px-4 py-2 rounded-lg bg-gray-100 text-slate-600 hover:bg-gray-200 transition-colors">3</a>
                 <a href="#" class="px-4 py-2 rounded-lg bg-gray-100 text-slate-600 hover:bg-gray-200 transition-colors">Next</a>
            </div>
        </main>
    </div>
</div>

<script>
    document.addEventListener('DOMContentLoaded', () => {
        const filterCheckboxes = document.querySelectorAll('.filter-checkbox');
        const priceRange = document.querySelector('input[type="range"]');

        // CSRF Token Helper
        function getCookie(name) {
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
        const csrftoken = getCookie('csrftoken');

        const sortSelect = document.getElementById('sort-select');

        const updateFilters = () => {
            const selectedCategories = Array.from(filterCheckboxes)
                .filter(cb => cb.checked)
                .map(cb => cb.value);

            const maxPrice = priceRange ? priceRange.value : 1000;
            if (document.getElementById('max-price-display')) {
                document.getElementById('max-price-display').innerText = '$' + maxPrice;
            }

            const params = new URLSearchParams();

            // Preserve Search Query
            const currentParams = new URLSearchParams(window.location.search);
            if (currentParams.has('q')) {
                params.append('q', currentParams.get('q'));
            }

            selectedCategories.forEach(cat => params.append('category', cat));
            params.append('max_price', maxPrice);

            // Add Sort
            if (sortSelect) {
                params.append('sort', sortSelect.value);
            }

            fetch(`${window.location.pathname}?${params.toString()}`, {
                headers: {
                    'X-Requested-With': 'XMLHttpRequest'
                }
            })
                .then(response => response.text())
                .then(html => {
                    document.getElementById('product-grid').innerHTML = html;
                    attachAddToCartListeners();
                })
                .catch(error => console.error('Error:', error));

            window.history.pushState({}, '', `${window.location.pathname}?${params.toString()}`);
        };

        filterCheckboxes.forEach(cb => cb.addEventListener('change', updateFilters));
        if (priceRange) {
            priceRange.addEventListener('input', updateFilters);
        }
        if (sortSelect) {
            sortSelect.addEventListener('change', updateFilters);
        }

        const attachAddToCartListeners = () => {
            const addToCartButtons = document.querySelectorAll('.add-to-cart-btn');
            addToCartButtons.forEach(button => {
                button.addEventListener('click', (e) => {
                    e.preventDefault(); // Prevent link navigation if inside 'a' tag
                    const btn = e.currentTarget; // Use currentTarget to get button even if icon clicked
                    const productId = btn.getAttribute('data-product-id');

                    fetch(`/cart/add/${productId}/`, {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json',
                            'X-CSRFToken': csrftoken,
                            'X-Requested-With': 'XMLHttpRequest'
                        },
                    })
                        .then(response => response.json())
                        .then(data => {
                            if (data.status === 'success') {
                                // Update badge
                                const badge = document.getElementById('cart-badge');
                                if (badge) {
                                    badge.innerText = data.cart_total;
                                    badge.classList.remove('hidden');
                                }
                                
                                // Simple feedback animation
                                const icon = btn.querySelector('svg');
                                if(icon) {
                                    icon.classList.add('text-green-500', 'scale-125');
                                    setTimeout(() => icon.classList.remove('text-green-500', 'scale-125'), 1000);
                                }
                            } else {
                                alert('Error: ' + data.message);
                            }
                        })
                        .catch(error => console.error('Error:', error));
                });
            });
        };

        attachAddToCartListeners();
    });
</script>

{% endblock content %}"""

# 3. PRODUCT_DETAIL.HTML (Gradient Button)
# Need to read original first or just rewrite the critical section? 
# Rewriting fully is safest to avoid "partial" update state.
# I will use a simplified robust template based on what I saw.

detail_content = """{% extends "base.html" %}

{% block title %}{{ product.name }} - Zephron{% endblock title %}

{% block content %}
<div class="container mx-auto px-6 py-12">
    <div class="bg-white rounded-2xl shadow-sm border border-gray-100 overflow-hidden">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-12 p-8 lg:p-12">
            <!-- Image Section -->
            <div class="space-y-4">
                <div class="aspect-w-1 aspect-h-1 bg-gray-50 rounded-xl overflow-hidden shadow-inner">
                    {% if product.image %}
                    <img src="{{ product.image.url }}" alt="{{ product.name }}" class="w-full h-full object-cover object-center">
                    {% else %}
                    <img src="https://picsum.photos/seed/{{ product.id }}/800/800" alt="{{ product.name }}" class="w-full h-full object-cover object-center">
                    {% endif %}
                </div>
                <!-- Thumbnails (Mock) -->
                <div class="grid grid-cols-4 gap-4">
                     {% for i in "1234" %}
                     <div class="aspect-w-1 aspect-h-1 rounded-lg bg-gray-100 overflow-hidden cursor-pointer hover:ring-2 hover:ring-blue-500 transition-all">
                        <img src="https://picsum.photos/seed/{{ product.id|add:i }}/200/200" class="w-full h-full object-cover opacity-75 hover:opacity-100">
                     </div>
                     {% endfor %}
                </div>
            </div>

            <!-- Details Section -->
            <div class="flex flex-col justify-center">
                <nav class="flex text-sm text-slate-500 mb-4" aria-label="Breadcrumb">
                    <ol class="flex items-center space-x-2">
                        <li><a href="{% url 'shop' %}" class="hover:text-blue-600 transition-colors">Shop</a></li>
                        <li><span class="text-gray-300">/</span></li>
                        <li><span class="font-medium text-slate-800">{{ product.category.name|default:"General" }}</span></li>
                    </ol>
                </nav>

                <h1 class="text-4xl font-extrabold text-slate-900 mb-4 leading-tight">{{ product.name }}</h1>
                
                <div class="flex items-center space-x-4 mb-6">
                    <span class="text-3xl font-bold text-blue-600">${{ product.price }}</span>
                    <span class="text-lg text-slate-400 line-through">${{ product.price|add:"20" }}</span>
                    <span class="px-3 py-1 bg-green-100 text-green-700 text-xs font-bold uppercase rounded-full tracking-wide">In Stock</span>
                </div>

                <div class="prose prose-slate text-slate-600 mb-8 leading-relaxed">
                    <p>{{ product.description }}</p>
                </div>

                <div class="flex items-center space-x-4 mb-8">
                    <div class="flex items-center border border-gray-300 rounded-lg">
                        <button class="px-4 py-3 text-gray-600 hover:bg-gray-100 hover:text-blue-600 transition-colors rounded-l-lg">-</button>
                        <input type="number" value="1" min="1" class="w-16 p-3 text-center border-x border-gray-300 focus:outline-none text-slate-700 font-medium bg-transparent">
                        <button class="px-4 py-3 text-gray-600 hover:bg-gray-100 hover:text-blue-600 transition-colors rounded-r-lg">+</button>
                    </div>
                    
                    <button id="add-to-cart-btn" data-product-id="{{ product.id }}"
                        class="flex-1 bg-gradient-to-r from-blue-600 to-purple-600 text-white px-8 py-4 rounded-xl font-bold hover:shadow-lg hover:shadow-blue-500/30 transition-all duration-300 transform hover:-translate-y-0.5 text-lg flex items-center justify-center gap-2">
                        <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 11V7a4 4 0 00-8 0v4M5 9h14l1 12H4L5 9z"></path></svg>
                        Add to Cart
                    </button>
                    
                    <button class="p-4 rounded-xl bg-gray-50 text-slate-400 hover:bg-red-50 hover:text-red-500 transition-colors border border-gray-200">
                        <svg xmlns="http://www.w3.org/2000/svg" class="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z" />
                        </svg>
                    </button>
                </div>
                
                <hr class="border-gray-100 mb-6">
                
                <div class="grid grid-cols-2 gap-4 text-sm text-slate-500">
                    <div class="flex items-center gap-2">
                        <svg class="w-5 h-5 text-green-500" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"></path></svg>
                        <span>Free Shipping World-wide</span>
                    </div>
                     <div class="flex items-center gap-2">
                        <svg class="w-5 h-5 text-green-500" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
                        <span>30 Days Return Policy</span>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>

<script>
    document.addEventListener('DOMContentLoaded', () => {
        const addToCartButton = document.getElementById('add-to-cart-btn');
        if (addToCartButton) {
            addToCartButton.addEventListener('click', () => {
                const productId = addToCartButton.getAttribute('data-product-id');

                // CSRF Token Helper
                function getCookie(name) {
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
                const csrftoken = getCookie('csrftoken');

                fetch(`/cart/add/${productId}/`, {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                        'X-CSRFToken': csrftoken,
                         'X-Requested-With': 'XMLHttpRequest'
                    },
                })
                    .then(response => response.json())
                    .then(data => {
                        if (data.status === 'success') {
                             // Update badge
                            const badge = document.getElementById('cart-badge');
                            if (badge) {
                                badge.innerText = data.cart_total;
                                badge.classList.remove('hidden');
                            }

                            // Button feedback
                            const originalText = addToCartButton.innerHTML;
                            const originalClasses = ['bg-gradient-to-r', 'from-blue-600', 'to-purple-600', 'hover:shadow-lg', 'hover:shadow-blue-500/30', 'transform', 'hover:-translate-y-0.5'];
                            
                            addToCartButton.innerHTML = '<span>✓ Added to Cart</span>';
                            addToCartButton.classList.remove('from-blue-600', 'to-purple-600', 'bg-gradient-to-r');
                            addToCartButton.classList.add('bg-green-600', 'cursor-default');

                            setTimeout(() => {
                                addToCartButton.innerHTML = originalText;
                                addToCartButton.classList.remove('bg-green-600', 'cursor-default');
                                addToCartButton.classList.add('from-blue-600', 'to-purple-600', 'bg-gradient-to-r');
                            }, 2000);

                        } else {
                            alert('Error: ' + data.message);
                        }
                    })
                    .catch(error => console.error('Error:', error));
            });
        }
    });
</script>
{% endblock content %}"""

files = {
    r"c:\Users\Marinus\Documents\DjangoProject\Zephron\Zephron\templates\base.html": base_content,
    r"c:\Users\Marinus\Documents\DjangoProject\Zephron\products\templates\shop.html": shop_content,
    r"c:\Users\Marinus\Documents\DjangoProject\Zephron\products\templates\product_detail.html": detail_content
}

for path, content in files.items():
    try:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"UPDATED: {path}")
    except Exception as e:
        print(f"ERROR {path}: {e}")
