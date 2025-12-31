
import os

# Define the files and their correct contents
# (I'll just paste the correct versions here)

fix_inventory = """{% extends 'dashboard_base.html' %}
{% load static %}

{% block title %}Inventory Management - Zephron{% endblock title %}

{% block content %}
<div class="space-y-6 animate-fade-in-up" x-data="inventoryManager()">
    <!-- Header -->
    <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
            <h1 class="text-2xl font-bold text-slate-900">Inventory Management</h1>
            <p class="text-sm font-medium text-slate-500">Quick stock adjustments and inventory tracking</p>
        </div>
        <div>
            <button @click="saveChanges()" x-show="hasChanges" :disabled="saving"
                class="inline-flex items-center gap-2 px-4 py-2 bg-falcon-blue text-white text-sm font-bold rounded-xl hover:bg-blue-600 transition-colors shadow-lg hover:shadow-xl transform active:scale-95 disabled:opacity-50 disabled:cursor-not-allowed">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"></path>
                </svg>
                <span x-text="saving ? 'Saving...' : 'Save Changes'"></span>
            </button>
        </div>
    </div>

    <!-- Filters & Search -->
    <div class="bg-white p-4 rounded-xl shadow-sm border border-slate-100">
        <form method="get" class="flex flex-col md:flex-row gap-4 items-end">
            <div class="w-full md:w-1/2">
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

            <div class="w-full md:w-1/3">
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

            <div class="w-full md:w-auto">
                <button type="submit"
                    class="w-full md:w-auto px-6 py-2 bg-slate-800 text-white text-sm font-bold rounded-lg hover:bg-slate-700 transition-colors">
                    Filter
                </button>
            </div>
        </form>
    </div>

    <!-- Success/Error Messages -->
    <div x-show="message" x-transition class="p-4 rounded-xl"
        :class="messageType === 'success' ? 'bg-emerald-50 text-emerald-700 border border-emerald-200' : 'bg-red-50 text-red-700 border border-red-200'">
        <p class="text-sm font-medium" x-text="message"></p>
    </div>

    <!-- Inventory Table -->
    <div class="bg-white rounded-2xl shadow-premium border border-slate-100 overflow-hidden">
        <div class="overflow-x-auto">
            <table class="w-full text-left">
                <thead class="bg-slate-50">
                    <tr>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider">Product Name
                        </th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider">SKU</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider text-center">
                            Current Stock</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider text-center">
                            Adjust Stock</th>
                    </tr>
                </thead>
                <tbody class="divide-y divide-slate-100">
                    {% for product in products %}
                    <tr class="hover:bg-slate-50/50 transition-colors group">
                        <td class="px-6 py-4">
                            <div class="flex flex-col">
                                <span class="text-sm font-bold text-slate-900">{{ product.name }}</span>
                                {% if product.category %}
                                <span class="text-xs text-slate-400">{{ product.category.name }}</span>
                                {% endif %}
                            </div>
                        </td>
                        <td class="px-6 py-4">
                            <span class="text-sm font-medium text-slate-600">{{ product.sku|default:"-" }}</span>
                        </td>
                        <td class="px-6 py-4 text-center">
                            {% if product.stock == 0 %}
                            <span
                                class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-red-50 text-red-600">Out
                                of Stock</span>
                            {% elif product.stock < product.low_stock_threshold|default:5 %} <span
                                class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-orange-50 text-orange-600">
                                Low: {{ product.stock }}</span>
                                {% else %}
                                <span
                                    class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-emerald-50 text-emerald-600">{{ product.stock }}</span>
                                {% endif %}
                        </td>
                        <td class="px-6 py-4">
                            <div class="flex items-center justify-center gap-2">
                                <button @click="decrementStock({{ product.id }}, {{ product.stock }})"
                                    class="p-1.5 text-slate-400 hover:text-red-600 hover:bg-red-50 rounded-lg transition-all">
                                    <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
                                            d="M20 12H4"></path>
                                    </svg>
                                </button>
                                <input type="number"
                                    :value="stockValues[{{ product.id }}] !== undefined ? stockValues[{{ product.id }}] : {{ product.stock }}"
                                    @input="updateStock({{ product.id }}, $event.target.value)" min="0"
                                    class="w-20 px-3 py-1.5 text-center text-sm font-bold border border-slate-200 rounded-lg focus:outline-none focus:ring-2 focus:ring-falcon-blue focus:border-falcon-blue transition-all">
                                <button @click="incrementStock({{ product.id }}, {{ product.stock }})"
                                    class="p-1.5 text-slate-400 hover:text-emerald-600 hover:bg-emerald-50 rounded-lg transition-all">
                                    <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
                                            d="M12 4v16m8-8H4"></path>
                                    </svg>
                                </button>
                            </div>
                        </td>
                    </tr>
                    {% empty %}
                    <tr>
                        <td colspan="4" class="px-6 py-12 text-center text-slate-500">
                            No products found matching your filters.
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
                <a href="?page={{ page_obj.previous_page_number }}{% if request.GET.search %}&search={{ request.GET.search }}{% endif %}{% if request.GET.category %}&category={{ request.GET.category }}{% endif %}"
                    class="px-3 py-1 text-sm bg-white border border-slate-200 rounded-lg hover:bg-slate-50 text-slate-600 transition-colors">Previous</a>
                {% endif %}

                {% if page_obj.has_next %}
                <a href="?page={{ page_obj.next_page_number }}{% if request.GET.search %}&search={{ request.GET.search }}{% endif %}{% if request.GET.category %}&category={{ request.GET.category }}{% endif %}"
                    class="px-3 py-1 text-sm bg-white border border-slate-200 rounded-lg hover:bg-slate-50 text-slate-600 transition-colors">Next</a>
                {% endif %}
            </div>
        </div>
        {% endif %}
    </div>
</div>

<script>
    function inventoryManager() {
        return {
            stockValues: {},
            originalValues: {},
            hasChanges: false,
            saving: false,
            message: '',
            messageType: 'success',

            updateStock(productId, value) {
                this.stockValues[productId] = parseInt(value) || 0;
                this.checkChanges();
            },

            incrementStock(productId, currentStock) {
                const current = this.stockValues[productId] !== undefined ? this.stockValues[productId] : currentStock;
                this.stockValues[productId] = current + 1;
                this.checkChanges();
            },

            decrementStock(productId, currentStock) {
                const current = this.stockValues[productId] !== undefined ? this.stockValues[productId] : currentStock;
                if (current > 0) {
                    this.stockValues[productId] = current - 1;
                    this.checkChanges();
                }
            },

            checkChanges() {
                this.hasChanges = Object.keys(this.stockValues).length > 0;
            },

            async saveChanges() {
                this.saving = true;
                this.message = '';

                const updates = Object.entries(this.stockValues).map(([productId, stock]) => ({
                    product_id: parseInt(productId),
                    stock: stock
                }));

                try {
                    const response = await fetch('{% url "dashboard:update_stock" %}', {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json',
                            'X-CSRFToken': '{{ csrf_token }}'
                        },
                        body: JSON.stringify({ updates })
                    });

                    const data = await response.json();

                    if (data.success) {
                        this.message = `Successfully updated ${data.updated_count} product(s)`;
                        this.messageType = 'success';
                        this.stockValues = {};
                        this.hasChanges = false;

                        // Reload page after 1.5 seconds to show updated values
                        setTimeout(() => window.location.reload(), 1500);
                    } else {
                        this.message = 'Error: ' + (data.error || 'Unknown error');
                        this.messageType = 'error';
                    }
                } catch (error) {
                    this.message = 'Error saving changes: ' + error.message;
                    this.messageType = 'error';
                } finally {
                    this.saving = false;
                    // Clear message after 5 seconds
                    setTimeout(() => this.message = '', 5000);
                }
            }
        }
    }
</script>
{% endblock content %}"""

fix_suppliers = """{% extends 'dashboard_base.html' %}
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
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider">Supplier Name</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider">Contact Person</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider">Phone</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider">Email</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider text-center">Assigned Products</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider text-right">Actions</th>
                    </tr>
                </thead>
                <tbody class="divide-y divide-slate-100">
                    {% for supplier in suppliers %}
                    <tr class="hover:bg-slate-50/50 transition-colors group">
                        <td class="px-6 py-4">
                            <span class="text-sm font-bold text-slate-900">{{ supplier.name }}</span>
                        </td>
                        <td class="px-6 py-4">
                            <span class="text-sm font-medium text-slate-600">{{ supplier.contact_name|default:"-" }}</span>
                        </td>
                        <td class="px-6 py-4">
                            <span class="text-sm font-medium text-slate-600">{{ supplier.contact_phone|default:"-" }}</span>
                        </td>
                        <td class="px-6 py-4">
                            {% if supplier.email %}
                            <a href="mailto:{{ supplier.email }}" class="text-sm text-falcon-blue hover:underline">{{ supplier.email }}</a>
                            {% else %}
                            <span class="text-sm text-slate-400">-</span>
                            {% endif %}
                        </td>
                        <td class="px-6 py-4 text-center">
                            <span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-blue-50 text-falcon-blue">{{ supplier.product_count }}</span>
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
                        <td colspan="6" class="px-6 py-12 text-center text-slate-500">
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

# Write files directly via open() to ensure we bypass any tool-layer issues
base_path = r'c:\Users\Marinus\Documents\DjangoProject\Zephron'
inv_path = os.path.join(base_path, 'dashboard', 'templates', 'catalog', 'inventory_list.html')
sup_path = os.path.join(base_path, 'dashboard', 'templates', 'catalog', 'supplier_list.html')

print(f"Applying fix to: {inv_path}")
with open(inv_path, 'w', encoding='utf-8') as f:
    f.write(fix_inventory)

print(f"Applying fix to: {sup_path}")
with open(sup_path, 'w', encoding='utf-8') as f:
    f.write(fix_suppliers)

# Verify by reading back just a small part
with open(inv_path, 'r', encoding='utf-8') as f:
    content = f.read()
    if '== cat.id' in content:
        print("VERIFIED: inventory_list.html fixed.")
    else:
        print("ERROR: inventory_list.html NOT fixed.")

with open(sup_path, 'r', encoding='utf-8') as f:
    content = f.read()
    if 'supplier.contact_name|default:"-" }}' in content:
        print("VERIFIED: supplier_list.html fixed.")
    else:
        print("ERROR: supplier_list.html NOT fixed.")
