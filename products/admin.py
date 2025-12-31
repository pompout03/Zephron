from django.contrib import admin
from .models import Product, Category
from django.utils.html import format_html

class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'regular_price', 'stock', 'available', 'stock_status')
    list_filter = ('available', 'category', 'created')
    list_editable = ('regular_price', 'stock', 'available')
    search_fields = ('name', 'description')
    list_per_page = 25
    actions = ['make_available', 'make_unavailable']

    def stock_status(self, obj):
        if obj.stock == 0:
            return format_html('<span style="color: red;">Out of Stock</span>')
        elif obj.stock < 10:
            return format_html('<span style="color: orange;">Low Stock ({})</span>', obj.stock)
        return format_html('<span style="color: green;">In Stock ({})</span>', obj.stock)
    stock_status.short_description = 'Stock Status'

    def make_available(self, request, queryset):
        updated = queryset.update(available=True)
        self.message_user(request, f'{updated} products marked as available.')
    make_available.short_description = 'Mark selected products as available'

    def make_unavailable(self, request, queryset):
        updated = queryset.update(available=False)
        self.message_user(request, f'{updated} products marked as unavailable.')
    make_unavailable.short_description = 'Mark selected products as unavailable'

class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}

admin.site.register(Product, ProductAdmin)
admin.site.register(Category, CategoryAdmin)
