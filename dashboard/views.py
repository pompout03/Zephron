from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Sum, Count, F, Q
from django.db.models.functions import TruncDay, TruncMonth
from django.utils import timezone
from datetime import timedelta
import json

from products.models import Product, Category, Supplier
from orders.models import Order, OrderItem
from .forms import ProductForm, SupplierForm

def get_sales_data(days=30):
    # Calculate date range
    end_date = timezone.now()
    start_date = end_date - timedelta(days=days)
    prev_start_date = start_date - timedelta(days=days)
    
    # Get sales data
    orders = Order.objects.filter(created__range=[start_date, end_date], paid=True)
    prev_orders = Order.objects.filter(created__range=[prev_start_date, start_date], paid=True)
    
    # Calculate metrics
    total_orders = orders.count()
    prev_total_orders = prev_orders.count()
    
    total_revenue = orders.aggregate(total=Sum(F('items__price') * F('items__quantity')))['total'] or 0
    prev_total_revenue = prev_orders.aggregate(total=Sum(F('items__price') * F('items__quantity')))['total'] or 0
    
    # Calculate Growth Percentages
    revenue_growth = 0
    if prev_total_revenue > 0:
        revenue_growth = ((total_revenue - prev_total_revenue) / prev_total_revenue) * 100
    elif total_revenue > 0:
        revenue_growth = 100
        
    order_growth = 0
    if prev_total_orders > 0:
        order_growth = ((total_orders - prev_total_orders) / prev_total_orders) * 100
    elif total_orders > 0:
        order_growth = 100
    
    # Get top selling products
    top_products = Product.objects.annotate(
        total_sold=Sum('order_items__quantity', filter=Q(order_items__order__paid=True))
    ).filter(total_sold__gt=0).order_by('-total_sold')[:5]
    
    # Get sales by category
    sales_by_category = Category.objects.annotate(
        total_sales=Sum(F('products__order_items__price') * F('products__order_items__quantity'), 
                       filter=Q(products__order_items__order__paid=True))
    ).filter(total_sales__gt=0).order_by('-total_sales')
    
    # Prepare Category Doughnut Data
    category_labels = [cat.name for cat in sales_by_category]
    category_data = [float(cat.total_sales or 0) for cat in sales_by_category]
    
    # Get daily sales for chart
    daily_sales = orders.annotate(
        day=TruncDay('created')
    ).values('day').annotate(
        total=Sum(F('items__price') * F('items__quantity')),
        count=Count('id')
    ).order_by('day')
    
    # Prepare chart data (filling gaps for 0-sales days)
    labels = []
    sales_trend = []
    order_trend = []
    
    data_map = {sale['day'].date(): sale for sale in daily_sales}
    
    for i in range(days):
        day_date = (start_date + timedelta(days=i+1)).date()
        labels.append(day_date.strftime('%b %d'))
        if day_date in data_map:
            sales_trend.append(float(data_map[day_date]['total'] or 0))
            order_trend.append(data_map[day_date]['count'])
        else:
            sales_trend.append(0.0)
            order_trend.append(0)
    
    avg_order_value = 0
    if total_orders > 0:
        avg_order_value = float(total_revenue) / total_orders
    
    # Get Pending Requests (Processing Orders)
    pending_requests = Order.objects.filter(status='processing').count()
    
    # Get Orders by Status for Pie Chart
    status_counts = Order.objects.values('status').annotate(count=Count('id'))
    status_data = {item['status']: item['count'] for item in status_counts}
    
    # Ensure all statuses are present for consistent coloring
    pie_labels = ['Pending', 'Processing', 'Shipped', 'Delivered', 'Returned', 'Cancelled']
    pie_data = [status_data.get(label.lower(), 0) for label in pie_labels]

    return {
        'total_orders': total_orders,
        'total_revenue': total_revenue,
        'avg_order_value': avg_order_value,
        'revenue_growth': round(revenue_growth, 1),
        'order_growth': round(order_growth, 1),
        'top_products': top_products,
        'sales_by_category': sales_by_category,
        'category_labels': category_labels,
        'category_data': category_data,
        'labels': labels,
        'sales_data': sales_trend,
        'order_data': order_trend,
        'days': days,
        'pending_requests': pending_requests,
        'pie_labels': pie_labels,
        'pie_data': pie_data,
    }

@staff_member_required
def dashboard_home(request):
    """
    Render the custom admin dashboard home page with comprehensive data.
    """
    # Get time period from request or default to 30 days
    days = int(request.GET.get('days', 30))
    
    # Get sales data
    sales_data = get_sales_data(days)
    
    # Get recent orders (last 5)
    recent_orders = Order.objects.select_related('user').order_by('-created')[:5]
    
    # Get low stock products
    low_stock_products = Product.objects.filter(stock__lt=5).order_by('stock')
    
    # Additional Quick Stats
    total_customers = Order.objects.values('email').distinct().count()
    
    context = {
        'page_title': 'Dashboard Overview',
        'recent_orders': recent_orders,
        'low_stock_products': low_stock_products[:5],
        'revenue_labels': json.dumps(sales_data['labels']),
        'revenue_data': json.dumps(sales_data['sales_data']),
        'order_data': json.dumps(sales_data['order_data']),
        'category_labels': json.dumps(sales_data['category_labels']),
        'category_data': json.dumps(sales_data['category_data']),
        'pie_labels': json.dumps(sales_data['pie_labels']),
        'pie_data': json.dumps(sales_data['pie_data']),
        'total_orders': sales_data['total_orders'],
        'total_revenue': sales_data['total_revenue'],
        'avg_order_value': sales_data['avg_order_value'],
        'revenue_growth': sales_data['revenue_growth'],
        'order_growth': sales_data['order_growth'],
        'pending_requests': sales_data['pending_requests'],
        'total_customers': total_customers,
        'top_products': sales_data['top_products'],
        'sales_by_category': sales_data['sales_by_category'],
        'days': days,
        'paystack_balance': 125000.00, # Mock Data
    }
    return render(request, 'dashboard_home.html', context)

@staff_member_required
def product_list(request):
    """
    Render the product list page with filtering and pagination.
    Only accessible to logged-in staff members.
    """
    products_list = Product.objects.all().order_by('-created')
    categories = Category.objects.all()

    # Filtering
    search_query = request.GET.get('search')
    if search_query:
        products_list = products_list.filter(
            Q(name__icontains=search_query) | 
            Q(sku__icontains=search_query)
        )

    category_id = request.GET.get('category')
    if category_id:
        products_list = products_list.filter(category_id=category_id)

    stock_status = request.GET.get('stock_status')
    if stock_status == 'in_stock':
        products_list = products_list.filter(stock__gt=0)
    elif stock_status == 'out_of_stock':
        products_list = products_list.filter(stock=0)
    elif stock_status == 'low_stock':
        # Assuming low stock threshold is 5 if not set on product (or use F expression if needed)
        # Using simple filter for consistent low stock definition across dashboard
        products_list = products_list.filter(stock__lt=5, stock__gt=0)
    
    # Pagination
    paginator = Paginator(products_list, 20) # 20 products per page
    page = request.GET.get('page')
    try:
        products = paginator.page(page)
    except PageNotAnInteger:
        products = paginator.page(1)
    except EmptyPage:
        products = paginator.page(paginator.num_pages)

    context = {
        'products': products,
        'categories': categories,
        'page_obj': products, # For pagination template
        'is_paginated': products.has_other_pages(),
        'page_title': 'Product Management'
    }
    return render(request, 'catalog/product_list.html', context)

@staff_member_required
def product_create(request):
    """
    Handle product creation for the custom admin dashboard.
    Only accessible to logged-in staff members.
    """
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('dashboard:dashboard_product_list') 
    else:
        form = ProductForm() 

    context = {
        'form': form,
        'page_title': 'Create New Product'
    }
    return render(request, 'product_create.html', context)

@staff_member_required
def product_update(request, pk):
    """
    Handle product update for the custom admin dashboard.
    Only accessible to logged-in staff members.
    """
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            return redirect('dashboard:dashboard_product_list')
    else:
        form = ProductForm(instance=product) 

    context = {
        'form': form,
        'page_title': f'Edit Product: {product.name}'
    }
    return render(request, 'product_update.html', context)

@staff_member_required
def product_delete(request, pk):
    """
    Handle product deletion for the custom admin dashboard.
    Only accessible to logged-in staff members.
    """
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        return redirect('dashboard:dashboard_product_list')
    
    context = {
        'product': product,
        'page_title': f'Delete Product: {product.name}'
    }
    return render(request, 'product_delete.html', context)

# --- Supplier Management Views ---

@staff_member_required
def supplier_list(request):
    """Render the supplier list page."""
    suppliers = Supplier.objects.annotate(
        product_count=Count('products')
    ).all()
    context = {
        'suppliers': suppliers,
        'page_title': 'Supplier Management'
    }
    return render(request, 'catalog/supplier_list.html', context)

@staff_member_required
def supplier_create(request):
    """Handle supplier creation."""
    if request.method == 'POST':
        form = SupplierForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard:supplier_list')
    else:
        form = SupplierForm()

    context = {
        'form': form,
        'page_title': 'Add New Supplier'
    }
    return render(request, 'catalog/supplier_form.html', context)

@staff_member_required
def supplier_edit(request, pk):
    """Handle supplier editing."""
    supplier = get_object_or_404(Supplier, pk=pk)
    if request.method == 'POST':
        form = SupplierForm(request.POST, instance=supplier)
        if form.is_valid():
            form.save()
            return redirect('dashboard:supplier_list')
    else:
        form = SupplierForm(instance=supplier)

    context = {
        'form': form,
        'page_title': f'Edit Supplier: {supplier.name}'
    }
    return render(request, 'catalog/supplier_form.html', context)

@staff_member_required
def supplier_delete(request, pk):
    """Handle supplier deletion."""
    supplier = get_object_or_404(Supplier, pk=pk)
    # Optional: check internal usage before delete, but pure deletion requested
    supplier.delete()
    return redirect('dashboard:supplier_list')

# --- Inventory Management Views ---

@staff_member_required
def inventory_list(request):
    """Render the inventory management page for quick stock adjustments."""
    products_list = Product.objects.select_related('category').all().order_by('name')
    
    # Filtering
    search_query = request.GET.get('search')
    if search_query:
        products_list = products_list.filter(
            Q(name__icontains=search_query) | 
            Q(sku__icontains=search_query)
        )
    
    category_id = request.GET.get('category')
    if category_id:
        products_list = products_list.filter(category_id=category_id)
    
    # Pagination
    paginator = Paginator(products_list, 50)  # 50 products per page for inventory
    page = request.GET.get('page')
    try:
        products = paginator.page(page)
    except PageNotAnInteger:
        products = paginator.page(1)
    except EmptyPage:
        products = paginator.page(paginator.num_pages)
    
    categories = Category.objects.all()
    
    context = {
        'products': products,
        'categories': categories,
        'page_obj': products,
        'is_paginated': products.has_other_pages(),
        'page_title': 'Inventory Management'
    }
    return render(request, 'catalog/inventory_list.html', context)

@staff_member_required
def update_stock(request):
    """Handle AJAX requests to update product stock levels."""
    from django.http import JsonResponse
    
    if request.method != 'POST':
        return JsonResponse({'success': False, 'error': 'Invalid request method'}, status=400)
    
    try:
        import json
        data = json.loads(request.body)
        updates = data.get('updates', [])
        
        updated_count = 0
        errors = []
        
        for update in updates:
            product_id = update.get('product_id')
            new_stock = update.get('stock')
            
            try:
                product = Product.objects.get(pk=product_id)
                product.stock = int(new_stock)
                product.save()
                updated_count += 1
            except Product.DoesNotExist:
                errors.append(f'Product {product_id} not found')
            except (ValueError, TypeError):
                errors.append(f'Invalid stock value for product {product_id}')
        
        return JsonResponse({
            'success': True,
            'updated_count': updated_count,
            'errors': errors
        })
    
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=500)