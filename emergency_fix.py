
import os

content = """{% extends "base.html" %}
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
                    <label
                        class="flex items-center text-slate-600 hover:text-blue-600 transition-colors cursor-pointer">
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

            <!-- Sort By Dropdown - FIXED SPACING -->
            <div class="mb-6">
                <h3 class="text-lg font-semibold text-slate-800 mb-4">Sort By</h3>
                <select id="sort-select"
                    class="block w-full px-4 py-3 rounded-xl border border-gray-200 bg-white text-slate-700 focus:border-blue-500 focus:ring-2 focus:ring-blue-100 transition-all duration-200 outline-none">
                    <option value="relevance" {% if request.GET.sort == 'relevance' %}selected{% endif %}>Relevance
                    </option>
                    <option value="price_asc" {% if request.GET.sort == 'price_asc' %}selected{% endif %}>Price: Low to
                        High</option>
                    <option value="price_desc" {% if request.GET.sort == 'price_desc' %}selected{% endif %}>Price: High to
                        Low</option>
                    <option value="newest" {% if request.GET.sort == 'newest' %}selected{% endif %}>Newest Arrivals
                    </option>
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
                <a href="#"
                    class="px-4 py-2 rounded-lg bg-gray-100 text-slate-600 hover:bg-gray-200 transition-colors">Prev</a>
                <a href="#" class="px-4 py-2 rounded-lg bg-slate-900 text-white shadow-md">1</a>
                <a href="#"
                    class="px-4 py-2 rounded-lg bg-gray-100 text-slate-600 hover:bg-gray-200 transition-colors">2</a>
                <a href="#"
                    class="px-4 py-2 rounded-lg bg-gray-100 text-slate-600 hover:bg-gray-200 transition-colors">3</a>
                <a href="#"
                    class="px-4 py-2 rounded-lg bg-gray-100 text-slate-600 hover:bg-gray-200 transition-colors">Next</a>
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
            // Add to Cart Logic
            const addToCartButtons = document.querySelectorAll('.add-to-cart-btn');
            addToCartButtons.forEach(button => {
                button.addEventListener('click', (e) => {
                    e.preventDefault();
                    const btn = e.currentTarget;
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
                                const badge = document.getElementById('cart-badge');
                                if (badge) {
                                    badge.innerText = data.cart_total;
                                    badge.classList.remove('hidden');
                                }
                                const icon = btn.querySelector('svg');
                                if (icon) {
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

            // Wishlist Toggle Logic (Dynamically attached)
            const wishlistButtons = document.querySelectorAll('.wishlist-btn');
            wishlistButtons.forEach(btn => {
                btn.addEventListener('click', (e) => {
                    e.preventDefault();
                    e.stopPropagation(); // Prevent navigating to product detail
                    const productId = btn.getAttribute('data-product-id');

                    fetch(`/wishlist/toggle/${productId}/`, {
                        method: 'POST',
                        headers: {
                            'X-CSRFToken': csrftoken,
                            'X-Requested-With': 'XMLHttpRequest'
                        }
                    })
                        .then(response => response.json())
                        .then(data => {
                            if (data.status === 'success') {
                                if (data.added) {
                                    btn.classList.add('text-red-500');
                                    btn.classList.remove('text-gray-400', 'hover:text-red-500');
                                    btn.querySelector('svg').classList.add('scale-125');
                                    setTimeout(() => btn.querySelector('svg').classList.remove('scale-125'), 200);
                                } else {
                                    btn.classList.remove('text-red-500');
                                    btn.classList.add('text-gray-400', 'hover:text-red-500');
                                }
                            } else {
                                // Redirect to login if needed
                                window.location.href = "{% url 'accounts:login' %}?next={{ request.path }}";
                            }
                        });
                });
            });
        };

        attachAddToCartListeners();
    });
</script>
{% endblock content %}"""

target_path = r"c:\Users\Marinus\Documents\DjangoProject\Zephron\products\templates\shop.html"

try:
    with open(target_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Successfully wrote to {target_path}")
except Exception as e:
    print(f"Failed to write to {target_path}: {e}")
