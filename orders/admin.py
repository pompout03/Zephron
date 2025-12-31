from django.contrib import admin
from .models import Order, OrderItem
from django.utils.html import format_html

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    raw_id_fields = ['product']
    extra = 0
    readonly_fields = ('get_cost',)
    
    def has_add_permission(self, request, obj=None):
        return False

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'first_name', 'last_name', 'email', 'address', 'city', 'paid', 'created', 'updated', 'order_total']
    list_filter = ['paid', 'created', 'updated', 'city']
    search_fields = ['first_name', 'last_name', 'email', 'id']
    inlines = [OrderItemInline]
    readonly_fields = ('created', 'updated')
    list_editable = ('paid',)
    date_hierarchy = 'created'
    
    def order_total(self, obj):
        return f'${obj.get_total_cost()}'
    order_total.short_description = 'Total'

@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ['order', 'product', 'price', 'quantity', 'get_cost']
    list_filter = ['order__paid', 'order__created', 'order__updated']
    search_fields = ['product__name', 'order__id']
    raw_id_fields = ['order', 'product']
    
    def get_cost(self, obj):
        return f'${obj.get_cost()}'
    get_cost.short_description = 'Total Cost'
