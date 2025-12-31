from django.urls import path
from . import views, views_orders, views_categories, views_attributes, views_shipments

app_name = 'dashboard' # Namespace for URLs

urlpatterns = [
    # Dashboard Home
    path('', views.dashboard_home, name='dashboard_home'),
    
    # Product Management
    path('products/', views.product_list, name='dashboard_product_list'),
    path('products/create/', views.product_create, name='dashboard_product_create'),
    path('products/edit/<int:pk>/', views.product_update, name='dashboard_product_update'),
    path('products/delete/<int:pk>/', views.product_delete, name='dashboard_product_delete'),
    
    # Category Management
    path('categories/', views_categories.category_list, name='category_list'),
    path('categories/create/', views_categories.category_list, name='category_create'),  # Handled in same view
    path('categories/edit/<int:pk>/', views_categories.category_update, name='category_update'),
    path('categories/delete/<int:pk>/', views_categories.category_delete, name='category_delete'),
    
    # Attribute Management
    path('attributes/', views_attributes.attribute_list, name='attribute_list'),
    path('attributes/create/', views_attributes.attribute_create, name='attribute_create'),
    path('attributes/edit/<int:pk>/', views_attributes.attribute_update, name='attribute_update'),
    path('attributes/delete/<int:pk>/', views_attributes.attribute_delete, name='attribute_delete'),
    
    # Attribute Terms
    path('attributes/<int:attribute_id>/terms/', views_attributes.attribute_terms, name='attribute_terms'),
    path('attributes/<int:attribute_id>/terms/create/', views_attributes.term_create, name='term_create'),
    path('attributes/<int:attribute_id>/terms/edit/<int:pk>/', views_attributes.term_update, name='term_update'),
    path('attributes/<int:attribute_id>/terms/delete/<int:pk>/', views_attributes.term_delete, name='term_delete'),
    
    # Supplier Management
    path('suppliers/', views.supplier_list, name='supplier_list'),
    path('suppliers/create/', views.supplier_create, name='supplier_create'),
    path('suppliers/edit/<int:pk>/', views.supplier_edit, name='supplier_edit'),
    path('suppliers/delete/<int:pk>/', views.supplier_delete, name='supplier_delete'),
    
    # Inventory Management
    path('inventory/', views.inventory_list, name='inventory_list'),
    path('inventory/update-stock/', views.update_stock, name='update_stock'),

    # Order Management
    path('orders/', views_orders.order_list, name='order_list'),
    path('orders/<int:order_id>/', views_orders.order_detail, name='order_detail'),
    path('invoices/', views_orders.invoice_list, name='invoice_list'),
    path('orders/<int:order_id>/invoice/', views_orders.generate_invoice, name='generate_invoice'),
    path('orders/<int:order_id>/packing-slip/', views_orders.generate_packing_slip, name='generate_packing_slip'),
    path('orders/<int:order_id>/send-email/', views_orders.send_order_email, name='send_order_email'),
    
    # Shipments & Returns
    path('shipments/', views_shipments.shipment_list, name='shipment_list'),
    path('returns/', views_shipments.return_list, name='return_list'),
    path('returns/<int:return_id>/process/', views_shipments.process_return, name='process_return'),
]
