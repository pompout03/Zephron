#!/usr/bin/env python
"""Fix Phase 4 templates with proper encoding"""

import os

# Order List Template with proper Django template syntax
ORDER_LIST_TEMPLATE = """{% extends 'dashboard_base.html' %}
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

    <!-- Tabbed Navigation -->
    <div class="bg-white rounded-xl shadow-sm border border-slate-100 overflow-hidden">
        <div class="flex overflow-x-auto border-b border-slate-200">
            <a href="?status=all" class="px-6 py-3 text-sm font-bold whitespace-nowrap transition-colors {% if active_tab == 'all' %}text-falcon-blue border-b-2 border-falcon-blue bg-blue-50{% else %}text-slate-600 hover:text-slate-900 hover:bg-slate-50{% endif %}">
                All Orders
            </a>
            <a href="?status=pending" class="px-6 py-3 text-sm font-bold whitespace-nowrap transition-colors {% if active_tab == 'pending' %}text-falcon-blue border-b-2 border-falcon-blue bg-blue-50{% else %}text-slate-600 hover:text-slate-900 hover:bg-slate-50{% endif %}">
                Pending
            </a>
            <a href="?status=processing" class="px-6 py-3 text-sm font-bold whitespace-nowrap transition-colors {% if active_tab == 'processing' %}text-falcon-blue border-b-2 border-falcon-blue bg-blue-50{% else %}text-slate-600 hover:text-slate-900 hover:bg-slate-50{% endif %}">
                Processing
            </a>
            <a href="?status=ready_to_ship" class="px-6 py-3 text-sm font-bold whitespace-nowrap transition-colors {% if active_tab == 'ready_to_ship' %}text-falcon-blue border-b-2 border-falcon-blue bg-blue-50{% else %}text-slate-600 hover:text-slate-900 hover:bg-slate-50{% endif %}">
                Ready to Ship
            </a>
            <a href="?status=shipped" class="px-6 py-3 text-sm font-bold whitespace-nowrap transition-colors {% if active_tab == 'shipped' %}text-falcon-blue border-b-2 border-falcon-blue bg-blue-50{% else %}text-slate-600 hover:text-slate-900 hover:bg-slate-50{% endif %}">
                Shipped
            </a>
            <a href="?status=delivered" class="px-6 py-3 text-sm font-bold whitespace-nowrap transition-colors {% if active_tab == 'delivered' %}text-falcon-blue border-b-2 border-falcon-blue bg-blue-50{% else %}text-slate-600 hover:text-slate-900 hover:bg-slate-50{% endif %}">
                Delivered
            </a>
            <a href="?status=cancelled" class="px-6 py-3 text-sm font-bold whitespace-nowrap transition-colors {% if active_tab == 'cancelled' %}text-falcon-blue border-b-2 border-falcon-blue bg-blue-50{% else %}text-slate-600 hover:text-slate-900 hover:bg-slate-50{% endif %}">
                Cancelled
            </a>
        </div>

        <!-- Search Bar -->
        <div class="p-4 bg-slate-50">
            <form method="get" class="flex gap-2">
                <input type="hidden" name="status" value="{{ active_tab }}">
                <div class="flex-1 relative">
                    <span class="absolute inset-y-0 left-0 flex items-center pl-3 text-slate-400">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"></path>
                        </svg>
                    </span>
                    <input type="text" name="q" value="{{ request.GET.q }}" placeholder="Search by customer name or email..." 
                        class="w-full py-2 pl-10 pr-4 text-sm bg-white border border-slate-200 rounded-lg focus:outline-none focus:ring-1 focus:ring-falcon-blue focus:border-falcon-blue transition-all">
                </div>
                <button type="submit" class="px-6 py-2 bg-slate-800 text-white text-sm font-bold rounded-lg hover:bg-slate-700 transition-colors">
                    Search
                </button>
            </form>
        </div>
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
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider">Payment Status</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider">Fulfillment Status</th>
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
                            {% elif order.status == 'ready_to_ship' %}
                            <span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-purple-50 text-purple-600">{{ order.get_status_display }}</span>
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
                <a href="?page={{ page_obj.previous_page_number }}{% if request.GET.q %}&q={{ request.GET.q }}{% endif %}&status={{ active_tab }}" class="px-3 py-1 text-sm bg-white border border-slate-200 rounded-lg hover:bg-slate-50 text-slate-600 transition-colors">Previous</a>
                {% endif %}

                {% if page_obj.has_next %}
                <a href="?page={{ page_obj.next_page_number }}{% if request.GET.q %}&q={{ request.GET.q }}{% endif %}&status={{ active_tab }}" class="px-3 py-1 text-sm bg-white border border-slate-200 rounded-lg hover:bg-slate-50 text-slate-600 transition-colors">Next</a>
                {% endif %}
            </div>
        </div>
        {% endif %}
    </div>
</div>
{% endblock content %}
"""

# Write order_list.html
order_list_path = r'dashboard\templates\dashboard\order_list.html'
with open(order_list_path, 'w', encoding='utf-8') as f:
    f.write(ORDER_LIST_TEMPLATE)
print(f"Written: {os.path.abspath(order_list_path)}")

# Order Detail Template - Note the spaces around == in line 30
ORDER_DETAIL_TEMPLATE = """{% extends 'dashboard_base.html' %}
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

    <!-- Action Panel -->
    <div class="bg-white rounded-xl shadow-sm border border-slate-100 p-6">
        <h2 class="text-lg font-bold text-slate-900 mb-4">Quick Actions</h2>
        <div class="flex flex-wrap gap-3">
            <a href="{% url 'dashboard:generate_invoice' order.id %}" target="_blank" class="inline-flex items-center gap-2 px-4 py-2 bg-falcon-blue text-white text-sm font-bold rounded-lg hover:bg-blue-600 transition-colors">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path>
                </svg>
                Generate Invoice
            </a>
            <a href="{% url 'dashboard:generate_packing_slip' order.id %}" target="_blank" class="inline-flex items-center gap-2 px-4 py-2 bg-purple-600 text-white text-sm font-bold rounded-lg hover:bg-purple-700 transition-colors">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2"></path>
                </svg>
                Print Packing Slip
            </a>
            <a href="{% url 'dashboard:send_order_email' order.id %}" class="inline-flex items-center gap-2 px-4 py-2 bg-emerald-600 text-white text-sm font-bold rounded-lg hover:bg-emerald-700 transition-colors">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"></path>
                </svg>
                Send Email Update
            </a>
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
                                <th class="px-6 py-3 text-xs font-bold text-slate-400 uppercase tracking-wider text-center">Quantity</th>
                                <th class="px-6 py-3 text-xs font-bold text-slate-400 uppercase tracking-wider text-center">Unit Price</th>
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
                                    <span class="text-sm font-medium text-slate-900">{{ item.quantity }}</span>
                                </td>
                                <td class="px-6 py-4 text-center">
                                    <span class="text-sm text-slate-600">${{ item.price }}</span>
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

            <!-- Order Timeline -->
            <div class="bg-white rounded-2xl shadow-premium border border-slate-100 overflow-hidden">
                <div class="px-6 py-4 border-b border-slate-50">
                    <h2 class="text-lg font-bold text-slate-900">Order Timeline</h2>
                </div>
                <div class="p-6">
                    <div class="relative">
                        <!-- Vertical line -->
                        <div class="absolute left-4 top-0 bottom-0 w-0.5 bg-slate-200"></div>
                        
                        <div class="space-y-6">
                            <!-- Order Created -->
                            <div class="relative flex gap-4">
                                <div class="flex-shrink-0 w-8 h-8 rounded-full bg-falcon-blue flex items-center justify-center z-10">
                                    <svg class="w-4 h-4 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"></path>
                                    </svg>
                                </div>
                                <div class="flex-1 pt-1">
                                    <p class="text-sm font-bold text-slate-900">Order Placed</p>
                                    <p class="text-xs text-slate-500">{{ order.created|date:"M d, Y" }} at {{ order.created|date:"P" }}</p>
                                </div>
                            </div>

                            <!-- Status History -->
                            {% for history in status_history %}
                            <div class="relative flex gap-4">
                                <div class="flex-shrink-0 w-8 h-8 rounded-full bg-slate-200 flex items-center justify-center z-10">
                                    <svg class="w-4 h-4 text-slate-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"></path>
                                    </svg>
                                </div>
                                <div class="flex-1 pt-1">
                                    <p class="text-sm font-bold text-slate-900">{{ history.get_status_display }}</p>
                                    <p class="text-xs text-slate-500">{{ history.created|date:"M d, Y" }} at {{ history.created|date:"P" }}</p>
                                    {% if history.notes %}
                                    <p class="text-xs text-slate-600 mt-1">{{ history.notes }}</p>
                                    {% endif %}
                                    {% if history.changed_by %}
                                    <p class="text-xs text-slate-400 mt-1">By: {{ history.changed_by.username }}</p>
                                    {% endif %}
                                </div>
                            </div>
                            {% endfor %}
                        </div>
                    </div>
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
                    {% if order.phone %}
                    <div class="pt-2 border-t border-slate-50">
                        <span class="text-xs font-bold text-slate-400 uppercase tracking-wider block mb-1">Phone</span>
                        <span class="text-sm text-slate-600">{{ order.phone }}</span>
                    </div>
                    {% endif %}
                    {% if order.user %}
                    <div class="pt-2 border-t border-slate-50">
                        <span class="text-xs font-bold text-slate-400 uppercase tracking-wider block mb-1">Registered User</span>
                        <span class="text-sm text-slate-600">Username: {{ order.user.username }}</span>
                    </div>
                    {% endif %}
                </div>
            </div>

            <!-- Shipping Address -->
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

            <!-- Billing Address -->
            {% if order.billing_address %}
            <div class="bg-white rounded-2xl shadow-premium border border-slate-100 overflow-hidden">
                <div class="px-6 py-4 border-b border-slate-50">
                    <h2 class="text-lg font-bold text-slate-900">Billing Address</h2>
                </div>
                <div class="p-6">
                    <p class="text-sm text-slate-600 leading-relaxed">
                        {{ order.billing_address }}<br>
                        {{ order.billing_city }}, {{ order.billing_postal_code }}
                    </p>
                </div>
            </div>
            {% endif %}

            <!-- Payment Status -->
            <div class="bg-white rounded-2xl shadow-premium border border-slate-100 overflow-hidden">
                <div class="px-6 py-4 border-b border-slate-50">
                    <h2 class="text-lg font-bold text-slate-900">Payment</h2>
                </div>
                <div class="p-6 space-y-2">
                    <div class="flex items-center justify-between">
                        <span class="text-sm text-slate-500">Method:</span>
                        <span class="text-sm font-bold text-slate-900">Stripe / Card</span>
                    </div>
                    <div class="flex items-center justify-between">
                        <span class="text-sm text-slate-500">Status:</span>
                        {% if order.paid %}
                        <span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-emerald-50 text-emerald-600">Paid</span>
                        {% else %}
                        <span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-red-50 text-red-600">Unpaid</span>
                        {% endif %}
                    </div>
                    {% if order.invoice_number %}
                    <div class="flex items-center justify-between pt-2 border-t border-slate-50">
                        <span class="text-sm text-slate-500">Invoice:</span>
                        <span class="text-sm font-bold text-slate-900">{{ order.invoice_number }}</span>
                    </div>
                    {% endif %}
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock content %}
"""

# Write order_detail.html
order_detail_path = r'dashboard\templates\dashboard\order_detail.html'
with open(order_detail_path, 'w', encoding='utf-8') as f:
    f.write(ORDER_DETAIL_TEMPLATE)
print(f"Written: {os.path.abspath(order_detail_path)}")

print("\nPhase 4 templates fixed successfully!")
