import os

# Fixed templates with no line breaks within Django tags

SHIPMENT_TEMPLATE = r'''{% extends 'dashboard_base.html' %}
{% load static %}

{% block title %}Shipments - Zephron{% endblock title %}

{% block content %}
<div class="space-y-6 animate-fade-in-up">
    <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
            <h1 class="text-2xl font-bold text-slate-900">Shipments</h1>
            <p class="text-sm font-medium text-slate-500">Track packages leaving the warehouse</p>
        </div>
    </div>
    <div class="bg-white p-4 rounded-xl shadow-sm border border-slate-100">
        <form method="get" class="flex flex-col md:flex-row gap-4 items-end">
            <div class="w-full md:w-1/2">
                <label for="q" class="block text-xs font-bold text-slate-500 uppercase tracking-wide mb-1">Search</label>
                <div class="relative">
                    <span class="absolute inset-y-0 left-0 flex items-center pl-3 text-slate-400">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"></path></svg>
                    </span>
                    <input type="text" name="q" id="q" value="{{ request.GET.q|default:'' }}" placeholder="Search by Shipment ID, Tracking #, or Order..." class="w-full py-2 pl-10 pr-4 text-sm bg-slate-50 border border-slate-200 rounded-lg focus:outline-none focus:ring-1 focus:ring-falcon-blue focus:border-falcon-blue transition-all">
                </div>
            </div>
            <div class="w-full md:w-auto">
                <button type="submit" class="w-full md:w-auto px-6 py-2 bg-slate-800 text-white text-sm font-bold rounded-lg hover:bg-slate-700 transition-colors">Search</button>
            </div>
        </form>
    </div>
    <div class="bg-white rounded-2xl shadow-premium border border-slate-100 overflow-hidden">
        <div class="overflow-x-auto">
            <table class="w-full text-left">
                <thead class="bg-slate-50">
                    <tr>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider">Shipment ID</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider">Order Reference</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider">Date Shipped</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider">Carrier</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider">Tracking Number</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider text-center">Status</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider text-right">Action</th>
                    </tr>
                </thead>
                <tbody class="divide-y divide-slate-100">
                    {% for shipment in shipments %}
                    <tr class="hover:bg-slate-50/50 transition-colors group">
                        <td class="px-6 py-4"><span class="text-sm font-bold text-slate-900">{{ shipment.shipment_id }}</span></td>
                        <td class="px-6 py-4"><a href="{% url 'dashboard:order_detail' shipment.order.id %}" class="text-sm font-medium text-falcon-blue hover:underline">#ORD-{{ shipment.order.id }}</a></td>
                        <td class="px-6 py-4"><span class="text-sm text-slate-600">{{ shipment.date_shipped|date:"M d, Y" }}</span></td>
                        <td class="px-6 py-4"><span class="text-sm font-medium text-slate-900">{{ shipment.carrier }}</span></td>
                        <td class="px-6 py-4">{% if shipment.tracking_url %}<a href="{{ shipment.tracking_url }}" target="_blank" class="text-sm font-mono text-falcon-blue hover:underline">{{ shipment.tracking_number }}</a>{% else %}<span class="text-sm font-mono text-slate-600">{{ shipment.tracking_number|default:"N/A" }}</span>{% endif %}</td>
                        <td class="px-6 py-4 text-center">{% if shipment.status == 'delivered' %}<span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-emerald-50 text-emerald-600">Delivered</span>{% elif shipment.status == 'out_for_delivery' %}<span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-blue-50 text-falcon-blue">Out for Delivery</span>{% elif shipment.status == 'failed' %}<span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-red-50 text-red-600">Failed</span>{% else %}<span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-slate-100 text-slate-600">In Transit</span>{% endif %}</td>
                        <td class="px-6 py-4 text-right"><button @click="$dispatch('track-shipment', { shipment: {{ shipment.id }}, id: '{{ shipment.shipment_id }}', carrier: '{{ shipment.carrier }}', tracking: '{{ shipment.tracking_number }}', status: '{{ shipment.get_status_display }}' })" class="inline-flex items-center gap-2 px-3 py-1 bg-white border border-slate-200 text-slate-600 text-xs font-bold rounded-lg hover:bg-slate-50 transition-colors">Track Package</button></td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="7" class="px-6 py-12 text-center text-slate-500">No shipments found.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
        {% if is_paginated %}
        <div class="border-t border-slate-100 px-6 py-4 flex items-center justify-between">
            <span class="text-sm text-slate-500">Page <span class="font-bold text-slate-700">{{ page_obj.number }}</span> of <span class="font-bold text-slate-700">{{ page_obj.paginator.num_pages }}</span></span>
            <div class="flex gap-2">
                {% if page_obj.has_previous %}<a href="?page={{ page_obj.previous_page_number }}{% if request.GET.q %}&q={{ request.GET.q }}{% endif %}" class="px-3 py-1 text-sm bg-white border border-slate-200 rounded-lg hover:bg-slate-50 text-slate-600 transition-colors">Previous</a>{% endif %}
                {% if page_obj.has_next %}<a href="?page={{ page_obj.next_page_number }}{% if request.GET.q %}&q={{ request.GET.q }}{% endif %}" class="px-3 py-1 text-sm bg-white border border-slate-200 rounded-lg hover:bg-slate-50 text-slate-600 transition-colors">Next</a>{% endif %}
            </div>
        </div>
        {% endif %}
    </div>
</div>
<div x-data="{ open: false, shipmentData: {} }" @track-shipment.window="open = true; shipmentData = $event.detail" x-show="open" x-cloak class="fixed inset-0 z-50 overflow-y-auto" style="display: none;">
    <div class="flex items-center justify-center min-h-screen px-4 pt-4 pb-20 text-center sm:block sm:p-0">
        <div x-show="open" x-transition:enter="ease-out duration-300" x-transition:enter-start="opacity-0" x-transition:enter-end="opacity-100" x-transition:leave="ease-in duration-200" x-transition:leave-start="opacity-100" x-transition:leave-end="opacity-0" class="fixed inset-0 transition-opacity bg-gray-500 bg-opacity-75" @click="open = false"></div>
        <span class="hidden sm:inline-block sm:align-middle sm:h-screen">&#8203;</span>
        <div x-show="open" x-transition:enter="ease-out duration-300" x-transition:enter-start="opacity-0 translate-y-4 sm:translate-y-0 sm:scale-95" x-transition:enter-end="opacity-100 translate-y-0 sm:scale-100" x-transition:leave="ease-in duration-200" x-transition:leave-start="opacity-100 translate-y-0 sm:scale-100" x-transition:leave-end="opacity-0 translate-y-4 sm:translate-y-0 sm:scale-95" class="inline-block align-bottom bg-white rounded-2xl text-left overflow-hidden shadow-xl transform transition-all sm:my-8 sm:align-middle sm:max-w-lg sm:w-full">
            <div class="bg-white px-6 pt-6 pb-4">
                <div class="flex items-start justify-between mb-4">
                    <h3 class="text-lg font-bold text-slate-900">Track Package</h3>
                    <button @click="open = false" class="text-slate-400 hover:text-slate-600"><svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path></svg></button>
                </div>
                <div class="space-y-4">
                    <div class="p-4 bg-slate-50 rounded-xl"><p class="text-xs font-bold text-slate-400 uppercase tracking-wider mb-1">Shipment ID</p><p class="text-sm font-bold text-slate-900" x-text="shipmentData.id"></p></div>
                    <div class="p-4 bg-slate-50 rounded-xl"><p class="text-xs font-bold text-slate-400 uppercase tracking-wider mb-1">Carrier</p><p class="text-sm font-bold text-slate-900" x-text="shipmentData.carrier"></p></div>
                    <div class="p-4 bg-slate-50 rounded-xl"><p class="text-xs font-bold text-slate-400 uppercase tracking-wider mb-1">Tracking Number</p><p class="text-sm font-mono text-slate-900" x-text="shipmentData.tracking"></p></div>
                    <div class="p-4 bg-slate-50 rounded-xl"><p class="text-xs font-bold text-slate-400 uppercase tracking-wider mb-1">Current Status</p><p class="text-sm font-bold text-falcon-blue" x-text="shipmentData.status"></p></div>
                </div>
            </div>
            <div class="bg-slate-50 px-6 py-4 flex justify-end gap-2">
                <button @click="open = false" class="px-4 py-2 bg-white border border-slate-200 text-slate-700 text-sm font-bold rounded-lg hover:bg-slate-50 transition-colors">Close</button>
            </div>
        </div>
    </div>
</div>
{% endblock content %}
'''

# Write shipment template
shipment_path = os.path.join('dashboard', 'templates', 'dashboard', 'shipment_list.html')
with open(shipment_path, 'w', encoding='utf-8', newline='\n') as f:
    f.write(SHIPMENT_TEMPLATE)

print(f"Successfully wrote {shipment_path}")
