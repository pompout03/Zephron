
import os

def write_if_changed(path, content):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Written: {path}")

product_list_content = r"""{% extends 'dashboard_base.html' %}
{% load static %}

{% block title %}Products - Zephron{% endblock title %}

{% block content %}
<div class="space-y-6 animate-fade-in-up">
    <!-- Header -->
    <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
            <h1 class="text-2xl font-bold text-slate-900">Products</h1>
            <p class="text-sm font-medium text-slate-500">Manage your product catalog</p>
        </div>
        <div>
            <a href="{% url 'dashboard:dashboard_product_create' %}"
                class="inline-flex items-center gap-2 px-4 py-2 bg-falcon-blue text-white text-sm font-bold rounded-xl hover:bg-blue-600 transition-colors shadow-lg hover:shadow-xl transform active:scale-95">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"></path>
                </svg>
                Add Product
            </a>
        </div>
    </div>

    <!-- Filters & Search -->
    <div class="bg-white p-4 rounded-xl shadow-sm border border-slate-100">
        <form method="get" class="flex flex-col md:flex-row gap-4 items-end">
            <div class="w-full md:w-1/3">
                <label for="search"
                    class="block text-xs font-bold text-slate-500 uppercase tracking-wide mb-1">Search</label>
                <div class="relative">
                    <span class="absolute inset-y-0 left-0 flex items-center pl-3 text-slate-400">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
                                d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"></path>
                        </svg>
                    </span>
                    <input type="text" name="search" id="search" value="{{ request.GET.search }}"
                        placeholder="Search by name, SKU..."
                        class="w-full py-2 pl-10 pr-4 text-sm bg-slate-50 border border-slate-200 rounded-lg focus:outline-none focus:ring-1 focus:ring-falcon-blue focus:border-falcon-blue transition-all">
                </div>
            </div>

            <div class="w-full md:w-1/4">
                <label for="category"
                    class="block text-xs font-bold text-slate-500 uppercase tracking-wide mb-1">Category</label>
                <select name="category" id="category"
                    class="w-full py-2 px-3 text-sm bg-slate-50 border border-slate-200 rounded-lg focus:outline-none focus:ring-1 focus:ring-falcon-blue focus:border-falcon-blue transition-all">
                    <option value="">All Categories</option>
                    {% for cat in categories %}
                    <option value="{{ cat.id }}" {% if request.GET.category|add:"0" == cat.id %}selected{% endif %}>{{ cat.name }}</option>
                    {% endfor %}
                </select>
            </div>

            <div class="w-full md:w-1/4">
                <label for="stock_status"
                    class="block text-xs font-bold text-slate-500 uppercase tracking-wide mb-1">Stock Status</label>
                <select name="stock_status" id="stock_status"
                    class="w-full py-2 px-3 text-sm bg-slate-50 border border-slate-200 rounded-lg focus:outline-none focus:ring-1 focus:ring-falcon-blue focus:border-falcon-blue transition-all">
                    <option value="">All</option>
                    <option value="in_stock" {% if request.GET.stock_status == 'in_stock' %}selected{% endif %}>In Stock</option>
                    <option value="low_stock" {% if request.GET.stock_status == 'low_stock' %}selected{% endif %}>Low Stock</option>
                    <option value="out_of_stock" {% if request.GET.stock_status == 'out_of_stock' %}selected{% endif %}>Out of Stock</option>
                </select>
            </div>

            <div class="w-full md:w-auto">
                <button type="submit"
                    class="w-full md:w-auto px-6 py-2 bg-slate-800 text-white text-sm font-bold rounded-lg hover:bg-slate-700 transition-colors">
                    Filter
                </button>
            </div>
        </form>
    </div>

    <!-- Products Table -->
    <div class="bg-white rounded-2xl shadow-premium border border-slate-100 overflow-hidden">
        <div class="overflow-x-auto">
            <table class="w-full text-left">
                <thead class="bg-slate-50">
                    <tr>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider w-16">Image</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider">Product Name
                        </th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider">SKU</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider">Category</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider text-right">Price
                        </th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider text-center">
                            Stock</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider text-right">
                            Actions</th>
                    </tr>
                </thead>
                <tbody class="divide-y divide-slate-100">
                    {% for product in products %}
                    <tr class="hover:bg-slate-50/50 transition-colors group">
                        <td class="px-6 py-4">
                            {% if product.image %}
                            <img src="{{ product.image.url }}" alt="{{ product.name }}"
                                class="w-10 h-10 object-cover rounded-lg border border-slate-200">
                            {% else %}
                            <div
                                class="w-10 h-10 bg-slate-100 rounded-lg flex items-center justify-center text-slate-400">
                                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
                                        d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z">
                                    </path>
                                </svg>
                            </div>
                            {% endif %}
                        </td>
                        <td class="px-6 py-4">
                            <div class="flex flex-col">
                                <span class="text-sm font-bold text-slate-900">{{ product.name }}</span>
                                <span class="text-xs text-slate-400">ID: {{ product.id }}</span>
                            </div>
                        </td>
                        <td class="px-6 py-4">
                            <span class="text-sm font-medium text-slate-600">{{ product.sku|default:"-" }}</span>
                        </td>
                        <td class="px-6 py-4">
                            {% if product.category %}
                            <span
                                class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-blue-50 text-falcon-blue">
                                {{ product.category.name }}
                            </span>
                            {% else %}
                            <span class="text-sm text-slate-400">-</span>
                            {% endif %}
                        </td>
                        <td class="px-6 py-4 text-right">
                            <span class="text-sm font-bold text-slate-900">${{ product.regular_price }}</span>
                        </td>
                        <td class="px-6 py-4 text-center">
                            {% if product.stock == 0 %}
                            <span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-red-50 text-red-600">Out of Stock</span>
                            {% elif product.stock < product.low_stock_threshold|default:5 %}
                            <span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-orange-50 text-orange-600">Low: {{ product.stock }}</span>
                            {% else %}
                            <span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-emerald-50 text-emerald-600">{{ product.stock }}</span>
                            {% endif %}
                        </td>
                        <td class="px-6 py-4 text-right flex items-center justify-end gap-2">
                            <a href="{% url 'dashboard:dashboard_product_update' product.id %}"
                                class="p-2 text-slate-400 hover:text-falcon-blue hover:bg-blue-50 rounded-lg transition-all">
                                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
                                        d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z">
                                    </path>
                                </svg>
                            </a>
                            <a href="{% url 'dashboard:dashboard_product_delete' product.id %}"
                                class="p-2 text-slate-400 hover:text-red-600 hover:bg-red-50 rounded-lg transition-all"
                                onclick="return confirm('Are you sure you want to delete this product?');">
                                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
                                        d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16">
                                    </path>
                                </svg>
                            </a>
                        </td>
                    </tr>
                    {% empty %}
                    <tr>
                        <td colspan="7" class="px-6 py-12 text-center text-slate-500">
                            No products found matching your filters. <a
                                href="{% url 'dashboard:dashboard_product_create' %}"
                                class="text-falcon-blue font-bold hover:underline">Create a new product</a>.
                        </td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>

        <!-- Pagination -->
        {% if is_paginated %}
        <div class="border-t border-slate-100 px-6 py-4 flex items-center justify-between">
            <span class="text-sm text-slate-500">
                Page <span class="font-bold text-slate-700">{{ page_obj.number }}</span> of <span
                    class="font-bold text-slate-700">{{ page_obj.paginator.num_pages }}</span>
            </span>
            <div class="flex gap-2">
                {% if page_obj.has_previous %}
                <a href="?page={{ page_obj.previous_page_number }}{% if request.GET.search %}&search={{ request.GET.search }}{% endif %}{% if request.GET.category %}&category={{ request.GET.category }}{% endif %}{% if request.GET.stock_status %}&stock_status={{ request.GET.stock_status }}{% endif %}"
                    class="px-3 py-1 text-sm bg-white border border-slate-200 rounded-lg hover:bg-slate-50 text-slate-600 transition-colors">Previous</a>
                {% endif %}

                {% if page_obj.has_next %}
                <a href="?page={{ page_obj.next_page_number }}{% if request.GET.search %}&search={{ request.GET.search }}{% endif %}{% if request.GET.category %}&category={{ request.GET.category }}{% endif %}{% if request.GET.stock_status %}&stock_status={{ request.GET.stock_status }}{% endif %}"
                    class="px-3 py-1 text-sm bg-white border border-slate-200 rounded-lg hover:bg-slate-50 text-slate-600 transition-colors">Next</a>
                {% endif %}
            </div>
        </div>
        {% endif %}
    </div>
</div>
{% endblock content %}"""

supplier_list_content = r"""{% extends 'dashboard_base.html' %}
{% block title %}Suppliers - Zephron{% endblock title %}

{% block content %}
<div class="space-y-6 animate-fade-in-up">
    <!-- Header -->
    <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
            <h1 class="text-2xl font-bold text-slate-900">Suppliers</h1>
            <p class="text-sm font-medium text-slate-500">Manage your product suppliers and logistics partners</p>
        </div>
        <div>
            <a href="{% url 'dashboard:supplier_create' %}"
                class="inline-flex items-center gap-2 px-4 py-2 bg-falcon-blue text-white text-sm font-bold rounded-xl hover:bg-blue-600 transition-colors shadow-lg hover:shadow-xl transform active:scale-95">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"></path>
                </svg>
                Add Supplier
            </a>
        </div>
    </div>

    <!-- Suppliers Table Card -->
    <div class="bg-white rounded-2xl shadow-premium border border-slate-100 overflow-hidden">
        <div class="overflow-x-auto">
            <table class="w-full text-left">
                <thead class="bg-slate-50">
                    <tr>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider">Supplier Name
                        </th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider">Contact Phone
                        </th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider">Address</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider text-right">
                            Actions</th>
                    </tr>
                </thead>
                <tbody class="divide-y divide-slate-100">
                    {% for supplier in suppliers %}
                    <tr class="hover:bg-slate-50/50 transition-colors group">
                        <td class="px-6 py-4">
                            <span class="text-sm font-bold text-slate-900">{{ supplier.name }}</span>
                        </td>
                        <td class="px-6 py-4">
                            <span class="text-sm font-medium text-slate-600">{{ supplier.contact_phone|default:"-" }}</span>
                        </td>
                        <td class="px-6 py-4">
                            <span class="text-sm text-slate-500 line-clamp-1">{{ supplier.address|default:"-" }}</span>
                        </td>
                        <td class="px-6 py-4 text-right flex items-center justify-end gap-2">
                            <a href="{% url 'dashboard:supplier_edit' supplier.id %}"
                                class="p-2 text-slate-400 hover:text-falcon-blue hover:bg-blue-50 rounded-lg transition-all">
                                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
                                        d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z">
                                    </path>
                                </svg>
                            </a>
                            <a href="{% url 'dashboard:supplier_delete' supplier.id %}"
                                class="p-2 text-slate-400 hover:text-red-600 hover:bg-red-50 rounded-lg transition-all"
                                onclick="return confirm('Are you sure you want to delete this supplier?');">
                                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
                                        d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16">
                                    </path>
                                </svg>
                            </a>
                        </td>
                    </tr>
                    {% empty %}
                    <tr>
                        <td colspan="4" class="px-6 py-12 text-center text-slate-500">
                            No suppliers found. <a href="{% url 'dashboard:supplier_create' %}"
                                class="text-falcon-blue font-bold hover:underline">Add your first supplier</a>.
                        </td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock content %}"""

order_list_content = r"""{% extends 'dashboard_base.html' %}
{% load static %}

{% block title %}Orders - Zephron{% endblock title %}

{% block content %}
<div class="space-y-6 animate-fade-in-up">
    <!-- Header -->
    <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
            <h1 class="text-2xl font-bold text-slate-900">Orders</h1>
            <p class="text-sm font-medium text-slate-500">Track and manage customer orders</p>
        </div>
    </div>

    <!-- Filters & Search -->
    <div class="bg-white p-4 rounded-xl shadow-sm border border-slate-100">
        <form method="get" class="flex flex-col md:flex-row gap-4 items-end">
            <div class="w-full md:w-1/3">
                <label for="q" class="block text-xs font-bold text-slate-500 uppercase tracking-wide mb-1">Search Orders</label>
                <div class="relative">
                    <span class="absolute inset-y-0 left-0 flex items-center pl-3 text-slate-400">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"></path>
                        </svg>
                    </span>
                    <input type="text" name="q" id="q" value="{{ request.GET.q }}" placeholder="Name or email..." 
                        class="w-full py-2 pl-10 pr-4 text-sm bg-slate-50 border border-slate-200 rounded-lg focus:outline-none focus:ring-1 focus:ring-falcon-blue focus:border-falcon-blue transition-all">
                </div>
            </div>

            <div class="w-full md:w-1/4">
                <label for="status" class="block text-xs font-bold text-slate-500 uppercase tracking-wide mb-1">Status</label>
                <select name="status" id="status" class="w-full py-2 px-3 text-sm bg-slate-50 border border-slate-200 rounded-lg focus:outline-none focus:ring-1 focus:ring-falcon-blue focus:border-falcon-blue transition-all">
                    <option value="">All Statuses</option>
                    {% for key, val in status_choices %}
                    <option value="{{ key }}" {% if request.GET.status == key %}selected{% endif %}>{{ val }}</option>
                    {% endfor %}
                </select>
            </div>

            <div class="w-full md:w-auto">
                <button type="submit" class="w-full md:w-auto px-6 py-2 bg-slate-800 text-white text-sm font-bold rounded-lg hover:bg-slate-700 transition-colors">
                    Filter
                </button>
            </div>
        </form>
    </div>

    <!-- Orders Table Card -->
    <div class="bg-white rounded-2xl shadow-premium border border-slate-100 overflow-hidden">
        <div class="overflow-x-auto">
            <table class="w-full text-left">
                <thead class="bg-slate-50">
                    <tr>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider">Order ID</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider">Customer</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider">Date</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider">Total</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider">Payment</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider">Status</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider text-right">Actions</th>
                    </tr>
                </thead>
                <tbody class="divide-y divide-slate-100">
                    {% for order in orders %}
                    <tr class="hover:bg-slate-50/50 transition-colors group">
                        <td class="px-6 py-4">
                            <span class="text-sm font-bold text-slate-900">#{{ order.id }}</span>
                        </td>
                        <td class="px-6 py-4">
                            <div class="flex flex-col">
                                <span class="text-sm font-bold text-slate-900">{{ order.first_name }} {{ order.last_name }}</span>
                                <span class="text-xs text-slate-400">{{ order.email }}</span>
                            </div>
                        </td>
                        <td class="px-6 py-4">
                            <span class="text-sm text-slate-600">{{ order.created|date:"M d, Y" }}</span>
                        </td>
                        <td class="px-6 py-4">
                            <span class="text-sm font-bold text-slate-900">${{ order.get_total_cost }}</span>
                        </td>
                        <td class="px-6 py-4">
                            {% if order.paid %}
                            <span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-emerald-50 text-emerald-600">Paid</span>
                            {% else %}
                            <span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-red-50 text-red-600">Unpaid</span>
                            {% endif %}
                        </td>
                        <td class="px-6 py-4">
                            {% if order.status == 'pending' %}
                            <span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-slate-100 text-slate-600">{{ order.get_status_display }}</span>
                            {% elif order.status == 'processing' %}
                            <span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-blue-50 text-falcon-blue">{{ order.get_status_display }}</span>
                            {% elif order.status == 'shipped' %}
                            <span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-orange-50 text-orange-600">{{ order.get_status_display }}</span>
                            {% elif order.status == 'delivered' %}
                            <span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-emerald-50 text-emerald-600">{{ order.get_status_display }}</span>
                            {% else %}
                            <span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-red-50 text-red-600">{{ order.get_status_display }}</span>
                            {% endif %}
                        </td>
                        <td class="px-6 py-4 text-right">
                            <a href="{% url 'dashboard:order_detail' order.id %}" class="inline-flex items-center gap-2 px-3 py-1 bg-white border border-slate-200 text-slate-600 text-xs font-bold rounded-lg hover:bg-slate-50 transition-colors">
                                View Details
                            </a>
                        </td>
                    </tr>
                    {% empty %}
                    <tr>
                        <td colspan="7" class="px-6 py-12 text-center text-slate-500">
                            No orders found.
                        </td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>

        <!-- Pagination -->
        {% if is_paginated %}
        <div class="border-t border-slate-100 px-6 py-4 flex items-center justify-between">
            <span class="text-sm text-slate-500">
                Page <span class="font-bold text-slate-700">{{ page_obj.number }}</span> of <span class="font-bold text-slate-700">{{ page_obj.paginator.num_pages }}</span>
            </span>
            <div class="flex gap-2">
                {% if page_obj.has_previous %}
                <a href="?page={{ page_obj.previous_page_number }}{% if request.GET.q %}&q={{ request.GET.q }}{% endif %}{% if request.GET.status %}&status={{ request.GET.status }}{% endif %}" class="px-3 py-1 text-sm bg-white border border-slate-200 rounded-lg hover:bg-slate-50 text-slate-600 transition-colors">Previous</a>
                {% endif %}

                {% if page_obj.has_next %}
                <a href="?page={{ page_obj.next_page_number }}{% if request.GET.q %}&q={{ request.GET.q }}{% endif %}{% if request.GET.status %}&status={{ request.GET.status }}{% endif %}" class="px-3 py-1 text-sm bg-white border border-slate-200 rounded-lg hover:bg-slate-50 text-slate-600 transition-colors">Next</a>
                {% endif %}
            </div>
        </div>
        {% endif %}
    </div>
</div>
{% endblock content %}"""

order_detail_content = r"""{% extends 'dashboard_base.html' %}
{% load static %}

{% block title %}Order #{{ order.id }} Details - Zephron{% endblock title %}

{% block content %}
<div class="space-y-6 animate-fade-in-up">
    <!-- Header -->
    <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div class="flex items-center gap-4">
            <a href="{% url 'dashboard:order_list' %}" class="p-2 bg-white border border-slate-200 text-slate-400 hover:text-slate-600 rounded-lg transition-colors">
                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 19l-7-7m0 0l7-7m-7 7h18"></path>
                </svg>
            </a>
            <div>
                <h1 class="text-2xl font-bold text-slate-900">Order #{{ order.id }}</h1>
                <p class="text-sm font-medium text-slate-500">Placed on {{ order.created|date:"M d, Y" }} at {{ order.created|date:"P" }}</p>
            </div>
        </div>
        <div class="flex items-center gap-3">
            <form method="post" class="flex items-center gap-2">
                {% csrf_token %}
                <select name="status" class="py-2 px-3 text-sm bg-white border border-slate-200 rounded-lg focus:outline-none focus:ring-1 focus:ring-falcon-blue transition-all">
                    {% for key, val in order.STATUS_CHOICES %}
                    <option value="{{ key }}" {% if order.status == key %}selected{% endif %}>{{ val }}</option>
                    {% endfor %}
                </select>
                <button type="submit" class="px-4 py-2 bg-slate-800 text-white text-sm font-bold rounded-lg hover:bg-slate-700 transition-colors">
                    Update Status
                </button>
            </form>
        </div>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- Main Details (Items) -->
        <div class="lg:col-span-2 space-y-6">
            <div class="bg-white rounded-2xl shadow-premium border border-slate-100 overflow-hidden">
                <div class="px-6 py-4 border-b border-slate-50">
                    <h2 class="text-lg font-bold text-slate-900">Order Items</h2>
                </div>
                <div class="overflow-x-auto">
                    <table class="w-full text-left">
                        <thead class="bg-slate-50">
                            <tr>
                                <th class="px-6 py-3 text-xs font-bold text-slate-400 uppercase tracking-wider">Product</th>
                                <th class="px-6 py-3 text-xs font-bold text-slate-400 uppercase tracking-wider text-center">Price</th>
                                <th class="px-6 py-3 text-xs font-bold text-slate-400 uppercase tracking-wider text-center">Qty</th>
                                <th class="px-6 py-3 text-xs font-bold text-slate-400 uppercase tracking-wider text-right">Total</th>
                            </tr>
                        </thead>
                        <tbody class="divide-y divide-slate-100">
                            {% for item in order.items.all %}
                            <tr>
                                <td class="px-6 py-4">
                                    <div class="flex items-center gap-4">
                                        {% if item.product.image %}
                                        <img src="{{ item.product.image.url }}" class="w-12 h-12 object-cover rounded-lg border border-slate-100">
                                        {% else %}
                                        <div class="w-12 h-12 bg-slate-50 rounded-lg flex items-center justify-center text-slate-400">
                                            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z"></path>
                                            </svg>
                                        </div>
                                        {% endif %}
                                        <div class="flex flex-col">
                                            <span class="text-sm font-bold text-slate-900">{{ item.product.name }}</span>
                                            <span class="text-xs text-slate-400">SKU: {{ item.product.sku|default:"N/A" }}</span>
                                        </div>
                                    </div>
                                </td>
                                <td class="px-6 py-4 text-center">
                                    <span class="text-sm text-slate-600">${{ item.price }}</span>
                                </td>
                                <td class="px-6 py-4 text-center">
                                    <span class="text-sm font-medium text-slate-900">{{ item.quantity }}</span>
                                </td>
                                <td class="px-6 py-4 text-right">
                                    <span class="text-sm font-bold text-slate-900">${{ item.get_cost }}</span>
                                </td>
                            </tr>
                            {% endfor %}
                        </tbody>
                        <tfoot class="bg-slate-50/50">
                            <tr>
                                <td colspan="3" class="px-6 py-4 text-right text-sm font-medium text-slate-500">Order Total:</td>
                                <td class="px-6 py-4 text-right text-lg font-bold text-falcon-blue">${{ order.get_total_cost }}</td>
                            </tr>
                        </tfoot>
                    </table>
                </div>
            </div>
        </div>

        <!-- Sidebar (Customer & Shipping) -->
        <div class="space-y-6">
            <!-- Customer Info -->
            <div class="bg-white rounded-2xl shadow-premium border border-slate-100 overflow-hidden">
                <div class="px-6 py-4 border-b border-slate-50">
                    <h2 class="text-lg font-bold text-slate-900">Customer</h2>
                </div>
                <div class="p-6 space-y-4">
                    <div class="flex items-center gap-3">
                        <div class="w-10 h-10 rounded-full bg-slate-100 flex items-center justify-center text-slate-500 font-bold">
                            {{ order.first_name|first }}{{ order.last_name|first }}
                        </div>
                        <div class="flex flex-col">
                            <span class="text-sm font-bold text-slate-900">{{ order.first_name }} {{ order.last_name }}</span>
                            <span class="text-xs text-slate-400">{{ order.email }}</span>
                        </div>
                    </div>
                {% if order.user %}
                    <div class="pt-4 border-t border-slate-50">
                        <span class="text-xs font-bold text-slate-400 uppercase tracking-wider block mb-2">Registered User</span>
                        <span class="text-sm text-slate-600">Username: {{ order.user.username }}</span>
                    </div>
                {% endif %}
                </div>
            </div>

            <!-- Shipping Info -->
            <div class="bg-white rounded-2xl shadow-premium border border-slate-100 overflow-hidden">
                <div class="px-6 py-4 border-b border-slate-50">
                    <h2 class="text-lg font-bold text-slate-900">Shipping Address</h2>
                </div>
                <div class="p-6">
                    <p class="text-sm text-slate-600 leading-relaxed">
                        {{ order.address }}<br>
                        {{ order.city }}, {{ order.postal_code }}
                    </p>
                </div>
            </div>

            <!-- Payment Status -->
            <div class="bg-white rounded-2xl shadow-premium border border-slate-100 overflow-hidden">
                <div class="px-6 py-4 border-b border-slate-50">
                    <h2 class="text-lg font-bold text-slate-900">Payment</h2>
                </div>
                <div class="p-6">
                    <div class="flex items-center justify-between">
                        <span class="text-sm text-slate-500">Method:</span>
                        <span class="text-sm font-bold text-slate-900">Stripe / Card</span>
                    </div>
                    <div class="flex items-center justify-between mt-2">
                        <span class="text-sm text-slate-500">Status:</span>
                        {% if order.paid %}
                        <span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-emerald-50 text-emerald-600">Paid</span>
                        {% else %}
                        <span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-red-50 text-red-600">Unpaid</span>
                        {% endif %}
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock content %}"""

# Define updated paths
cwd = os.getcwd()
p_path = os.path.join(cwd, 'dashboard', 'templates', 'catalog', 'product_list.html')
s_path = os.path.join(cwd, 'dashboard', 'templates', 'catalog', 'supplier_list.html')
ol_path = os.path.join(cwd, 'dashboard', 'templates', 'dashboard', 'order_list.html')
od_path = os.path.join(cwd, 'dashboard', 'templates', 'dashboard', 'order_detail.html')

# Ensure directories exist
os.makedirs(os.path.dirname(ol_path), exist_ok=True)

# Write files
write_if_changed(p_path, product_list_content)
write_if_changed(s_path, supplier_list_content)
write_if_changed(ol_path, order_list_content)
write_if_changed(od_path, order_detail_content)
