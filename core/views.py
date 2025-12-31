from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q

def home(request):
    return redirect('shop')

# Placeholder views for navigation
from products.models import Product, Category # Import Category

def shop_view(request):
    products = Product.objects.all()
    categories = Category.objects.all()

    # Search
    query = request.GET.get('q')
    if query:
        products = products.filter(Q(name__icontains=query) | Q(description__icontains=query))

    # Filtering
    category_slugs = request.GET.getlist('category')
    if category_slugs:
        products = products.filter(category__slug__in=category_slugs)

    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    if min_price:
        products = products.filter(price__gte=min_price)
    if max_price:
        products = products.filter(price__lte=max_price)

    # Sorting
    sort_by = request.GET.get('sort', 'relevance')
    if sort_by == 'price_asc':
        products = products.order_by('price')
    elif sort_by == 'price_desc':
        products = products.order_by('-price')
    elif sort_by == 'newest':
        products = products.order_by('-id')
    # relevance is default (no order change)

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return render(request, 'product_list_partial.html', {'products': products})

    context = {
        'products': products,
        'categories': categories,
    }
    return render(request, 'shop.html', context)

def categories_view(request):
    return HttpResponse("<h1>Categories Page</h1><p>This is the categories page content.</p>")

def cart_view(request):
    return HttpResponse("<h1>Cart Page</h1><p>This is the cart page content.</p>")

def product_detail(request, pk):
    """
    Display a single product's details.
    """
    product = get_object_or_404(Product, pk=pk)
    context = {'product': product}
    return render(request, 'product_detail.html', context)