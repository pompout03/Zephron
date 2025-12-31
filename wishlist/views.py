from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from products.models import Product
from .models import Wishlist

@login_required
def toggle_wishlist(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    wishlist, created = Wishlist.objects.get_or_create(user=request.user)
    
    if product in wishlist.products.all():
        wishlist.products.remove(product)
        added = False
    else:
        wishlist.products.add(product)
        added = True
        
    return JsonResponse({'status': 'success', 'added': added, 'count': wishlist.products.count()})

@login_required
def bucket_list(request): # Renamed to bucket_list as per internal naming convention, effectively my_wishlist
    wishlist, created = Wishlist.objects.get_or_create(user=request.user)
    context = {
        'products': wishlist.products.all(),
        'page_title': 'My Wishlist'
    }
    return render(request, 'wishlist/bucket_list.html', context)
