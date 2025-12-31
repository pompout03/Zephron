import os

RETURN_TEMPLATE = '''{% extends 'dashboard_base.html' %}
{% load static %}

{% block title %}Returns (RMA) - Zephron{% endblock title %}

{% block content %}
<div class="space-y-6 animate-fade-in-up" x-data="{ processReturnModal: false, selectedReturn: {} }">
    <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
            <h1 class="text-2xl font-bold text-slate-900">Returns (RMA)</h1>
            <p class="text-sm font-medium text-slate-500">Manage customer return requests</p>
        </div>
    </div>
    <div class="bg-white rounded-xl shadow-sm border border-slate-100 overflow-hidden">
        <div class="flex overflow-x-auto border-b border-slate-200 scrollbar-hide">
            <a href="?status=pending" class="px-6 py-3 text-sm font-bold whitespace-nowrap transition-colors {% if active_tab == 'pending' %}text-orange-600 border-b-2 border-orange-600 bg-orange-50{% else %}text-slate-600 hover:text-slate-900 hover:bg-slate-50{% endif %}">Pending Requests</a>
            <a href="?status=approved" class="px-6 py-3 text-sm font-bold whitespace-nowrap transition-colors {% if active_tab == 'approved' %}text-orange-600 border-b-2 border-orange-600 bg-orange-50{% else %}text-slate-600 hover:text-slate-900 hover:bg-slate-50{% endif %}">Approved</a>
            <a href="?status=rejected" class="px-6 py-3 text-sm font-bold whitespace-nowrap transition-colors {% if active_tab == 'rejected' %}text-orange-600 border-b-2 border-orange-600 bg-orange-50{% else %}text-slate-600 hover:text-slate-900 hover:bg-slate-50{% endif %}">Rejected</a>
            <a href="?status=completed" class="px-6 py-3 text-sm font-bold whitespace-nowrap transition-colors {% if active_tab == 'completed' %}text-orange-600 border-b-2 border-orange-600 bg-orange-50{% else %}text-slate-600 hover:text-slate-900 hover:bg-slate-50{% endif %}">Completed</a>
        </div>
        <div class="p-4 bg-slate-50/50">
            <form method="get" class="flex gap-2">
                <input type="hidden" name="status" value="{{ active_tab }}">
                <div class="flex-1 relative">
                    <span class="absolute inset-y-0 left-0 flex items-center pl-3 text-slate-400">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"></path></svg>
                    </span>
                    <input type="text" name="q" value="{{ request.GET.q|default:'' }}" placeholder="Search by Return ID or Order..." class="w-full py-2 pl-10 pr-4 text-sm bg-white border border-slate-200 rounded-lg focus:outline-none focus:ring-1 focus:ring-orange-500 focus:border-orange-500 transition-all">
                </div>
                <button type="submit" class="px-6 py-2 bg-slate-800 text-white text-sm font-bold rounded-lg hover:bg-slate-700 transition-colors shadow-sm">Search</button>
            </form>
        </div>
    </div>
    <div class="bg-white rounded-2xl shadow-premium border border-slate-100 overflow-hidden">
        <div class="overflow-x-auto">
            <table class="w-full text-left">
                <thead class="bg-slate-50">
                    <tr>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider">Return ID</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider">Order ID</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider">Customer</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider">Item</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider">Reason</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider text-center">Status</th>
                        <th class="px-6 py-4 text-xs font-bold text-slate-400 uppercase tracking-wider text-right">Actions</th>
                    </tr>
                </thead>
                <tbody class="divide-y divide-slate-100">
                    {% for return in returns %}
                    <tr class="hover:bg-slate-50/50 transition-colors group">
                        <td class="px-6 py-4"><span class="text-sm font-bold text-slate-900">{{ return.return_id }}</span></td>
                        <td class="px-6 py-4"><a href="{% url 'dashboard:order_detail' return.order.id %}" class="text-sm font-medium text-falcon-blue hover:underline">#ORD-{{ return.order.id }}</a></td>
                        <td class="px-6 py-4"><span class="text-sm text-slate-600">{{ return.order.first_name }} {{ return.order.last_name }}</span></td>
                        <td class="px-6 py-4"><span class="text-sm text-slate-700 truncate max-w-xs block">{{ return.item.product.name }}</span></td>
                        <td class="px-6 py-4"><span class="text-sm text-slate-600">{{ return.get_reason_display }}</span></td>
                        <td class="px-6 py-4 text-center">{% if return.status == 'pending' %}<span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-orange-50 text-orange-600">Pending</span>{% elif return.status == 'approved' %}<span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-amber-50 text-amber-600">Approved</span>{% elif return.status == 'rejected' %}<span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-red-50 text-red-600">Rejected</span>{% else %}<span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-emerald-50 text-emerald-600">Completed</span>{% endif %}</td>
                        <td class="px-6 py-4 text-right">{% if return.status == 'pending' %}<button @click="processReturnModal = true; selectedReturn = { id: {{ return.id }}, return_id: '{{ return.return_id }}',  order_id: '{{ return.order.id }}', customer: '{{ return.order.first_name }} {{ return.order.last_name }}', item: '{{ return.item.product.name }}', reason: '{{ return.get_reason_display }}', note: '{{ return.customer_note|default:'No note provided'|escapejs }}' }" class="inline-flex items-center gap-2 px-3 py-1 bg-orange-600 text-white text-xs font-bold rounded-lg hover:bg-orange-700 transition-colors">Process Return</button>{% else %}<span class="text-xs text-slate-400">Processed</span>{% endif %}</td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="7" class="px-6 py-12 text-center text-slate-500">No returns found for this status.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
        {% if is_paginated %}
        <div class="border-t border-slate-100 px-6 py-4 flex items-center justify-between">
            <span class="text-sm text-slate-500">Page <span class="font-bold text-slate-700">{{ page_obj.number }}</span> of <span class="font-bold text-slate-700">{{ page_obj.paginator.num_pages }}</span></span>
            <div class="flex gap-2">
                {% if page_obj.has_previous %}<a href="?page={{ page_obj.previous_page_number }}{% if request.GET.q %}&q={{ request.GET.q }}{% endif %}&status={{ active_tab }}" class="px-3 py-1 text-sm bg-white border border-slate-200 rounded-lg hover:bg-slate-50 text-slate-600 transition-colors">Previous</a>{% endif %}
                {% if page_obj.has_next %}<a href="?page={{ page_obj.next_page_number }}{% if request.GET.q %}&q={{ request.GET.q }}{% endif %}&status={{ active_tab }}" class="px-3 py-1 text-sm bg-white border border-slate-200 rounded-lg hover:bg-slate-50 text-slate-600 transition-colors">Next</a>{% endif %}
            </div>
        </div>
        {% endif %}
    </div>
    <div x-show="processReturnModal" x-cloak class="fixed inset-0 z-50 overflow-y-auto" style="display: none;">
        <div class="flex items-center justify-center min-h-screen px-4 pt-4 pb-20 text-center sm:block sm:p-0">
            <div x-show="processReturnModal" x-transition:enter="ease-out duration-300" x-transition:enter-start="opacity-0" x-transition:enter-end="opacity-100" x-transition:leave="ease-in duration-200" x-transition:leave-start="opacity-100" x-transition:leave-end="opacity-0" class="fixed inset-0 transition-opacity bg-gray-500 bg-opacity-75" @click="processReturnModal = false"></div>
            <span class="hidden sm:inline-block sm:align-middle sm:h-screen">&#8203;</span>
            <div x-show="processReturnModal" x-transition:enter="ease-out duration-300" x-transition:enter-start="opacity-0 translate-y-4 sm:translate-y-0 sm:scale-95" x-transition:enter-end="opacity-100 translate-y-0 sm:scale-100" x-transition:leave="ease-in duration-200" x-transition:leave-start="opacity-100 translate-y-0 sm:scale-100" x-transition:leave-end="opacity-0 translate-y-4 sm:translate-y-0 sm:scale-95" class="inline-block align-bottom bg-white rounded-2xl text-left overflow-hidden shadow-xl transform transition-all sm:my-8 sm:align-middle sm:max-w-lg sm:w-full">
                <div class="bg-white px-6 pt-6 pb-4">
                    <div class="flex items-start justify-between mb-4">
                        <div>
                            <h3 class="text-lg font-bold text-slate-900">Return Request for Order <span x-text="'#' + selectedReturn.order_id"></span></h3>
                            <p class="text-sm text-slate-500">Return ID: <span x-text="selectedReturn.return_id"></span></p>
                        </div>
                        <button @click="processReturnModal = false" class="text-slate-400 hover:text-slate-600"><svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path></svg></button>
                    </div>
                    <div class="space-y-4 mb-6">
                        <div class="p-4 bg-slate-50 rounded-xl"><p class="text-xs font-bold text-slate-400 uppercase tracking-wider mb-1">Customer</p><p class="text-sm font-bold text-slate-900" x-text="selectedReturn.customer"></p></div>
                        <div class="p-4 bg-slate-50 rounded-xl"><p class="text-xs font-bold text-slate-400 uppercase tracking-wider mb-1">Item</p><p class="text-sm text-slate-700" x-text="selectedReturn.item"></p></div>
                        <div class="p-4 bg-slate-50 rounded-xl"><p class="text-xs font-bold text-slate-400 uppercase tracking-wider mb-1">Reason</p><p class="text-sm text-slate-700" x-text="selectedReturn.reason"></p></div>
                        <div class="p-4 bg-orange-50 border border-orange-100 rounded-xl"><p class="text-xs font-bold text-orange-700 uppercase tracking-wider mb-1">Customer Note</p><p class="text-sm text-slate-700" x-text="selectedReturn.note"></p></div>
                    </div>
                    <div class="space-y-2" x-data="{ action: '', rejectionReason: '' }">
                        <div x-show="action === ''" class="space-y-2">
                            <button @click="action = 'approve'" class="w-full px-4 py-3 bg-emerald-600 text-white text-sm font-bold rounded-lg hover:bg-emerald-700 transition-colors">✓ Approve Return</button>
                            <button @click="action = 'refund'" class="w-full px-4 py-3 bg-blue-600 text-white text-sm font-bold rounded-lg hover:bg-blue-700 transition-colors">💳 Refund Immediately</button>
                            <button @click="action = 'reject'" class="w-full px-4 py-3 bg-red-600 text-white text-sm font-bold rounded-lg hover:bg-red-700 transition-colors">✗ Reject Return</button>
                        </div>
                        <div x-show="action === 'approve'" class="p-4 bg-emerald-50 border border-emerald-200 rounded-xl">
                            <p class="text-sm text-emerald-900 mb-3">Are you sure you want to approve this return? Customer will be notified to ship the item back.</p>
                            <div class="flex gap-2">
                                <button @click="submitAction('approve')" class="flex-1 px-4 py-2 bg-emerald-600 text-white text-sm font-bold rounded-lg hover:bg-emerald-700">Confirm Approval</button>
                                <button @click="action = ''" class="px-4 py-2 bg-white border border-slate-200 text-slate-700 text-sm font-bold rounded-lg hover:bg-slate-50">Cancel</button>
                            </div>
                        </div>
                        <div x-show="action === 'refund'" class="p-4 bg-blue-50 border border-blue-200 rounded-xl">
                            <p class="text-sm text-blue-900 mb-3">Process immediate refund? This will complete the return and close the ticket.</p>
                            <div class="flex gap-2">
                                <button @click="submitAction('refund')" class="flex-1 px-4 py-2 bg-blue-600 text-white text-sm font-bold rounded-lg hover:bg-blue-700">Process Refund</button>
                                <button @click="action = ''" class="px-4 py-2 bg-white border border-slate-200 text-slate-700 text-sm font-bold rounded-lg hover:bg-slate-50">Cancel</button>
                            </div>
                        </div>
                        <div x-show="action === 'reject'" class="p-4 bg-red-50 border border-red-200 rounded-xl">
                            <p class="text-sm text-red-900 mb-2">Rejection Reason (will be emailed to customer):</p>
                            <textarea x-model="rejectionReason" rows="3" placeholder="Enter reason for rejection..." class="w-full p-3 text-sm bg-white border border-red-200 rounded-lg focus:outline-none focus:ring-1 focus:ring-red-500 mb-3"></textarea>
                            <div class="flex gap-2">
                                <button @click="if(rejectionReason.trim()) submitAction('reject', rejectionReason); else alert('Please provide a rejection reason')" class="flex-1 px-4 py-2 bg-red-600 text-white text-sm font-bold rounded-lg hover:bg-red-700">Confirm Rejection</button>
                                <button @click="action = ''; rejectionReason = ''" class="px-4 py-2 bg-white border border-slate-200 text-slate-700 text-sm font-bold rounded-lg hover:bg-slate-50">Cancel</button>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>

<script>
function submitAction(actionType, reason = '') {
    const returnId = Alpine.store('processReturn')?.id || document.querySelector('[x-data]').__x.$data.selectedReturn.id;
    const formData = new FormData();
    formData.append('action', actionType);
    formData.append('csrfmiddlewaretoken', '{{ csrf_token }}');
    if (reason) formData.append('rejection_reason', reason);

    fetch(`/dashboard/returns/${returnId}/process/`, {
        method: 'POST',
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            alert(data.message);
            location.reload();
        } else {
            alert(data.message || 'An error occurred');
        }
    })
    .catch(error => {
        console.error('Error:', error);
        alert('Failed to process return. Please try again.');
    });
}
</script>

{% endblock content %}
'''

# Write return template
return_path = os.path.join('dashboard', 'templates', 'dashboard', 'return_list.html')
with open(return_path, 'w', encoding='utf-8', newline='\n') as f:
    f.write(RETURN_TEMPLATE)

print(f"Successfully wrote {return_path}")
