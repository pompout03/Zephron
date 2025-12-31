from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from products.models import Product
from .models import Cart, CartItem

def _get_cart(request):
    cart_id = request.session.get('cart_id')
    # If no cart from session, try to find the user's last cart
    if not cart_id and request.user.is_authenticated:
        # Prioritize carts with items
        cart = Cart.objects.filter(user=request.user, items__isnull=False).distinct().order_by('-updated_at').first()
        if not cart:
            # Fallback to any cart
            cart = Cart.objects.filter(user=request.user).order_by('-updated_at').first()
            
        if cart:
            cart_id = cart.id

    if cart_id:
        try:
            cart = Cart.objects.get(id=cart_id)
        except Cart.DoesNotExist:
            cart = Cart.objects.create()
    else:
        cart = Cart.objects.create()
    
    # Check if user is authenticated and cart doesn't have a user, assign it
    if request.user.is_authenticated and not cart.user:
        cart.user = request.user
        cart.save()
    
    request.session['cart_id'] = cart.id
    return cart

def add_to_cart(request, product_id):
    if request.method == 'POST' or request.headers.get('x-requested-with') == 'XMLHttpRequest':
        product = get_object_or_404(Product, id=product_id)
        cart = _get_cart(request)
        
        cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)
        if not created:
            cart_item.quantity += 1
            cart_item.save()
        
        return JsonResponse({
            'status': 'success', 
            'message': 'Added to cart', 
            'cart_total': cart.total_items
        })
    return JsonResponse({'status': 'error', 'message': 'Invalid request'}, status=400)

def remove_from_cart(request, item_id):
    """Remove an item completely from the cart"""
    if request.method == 'POST':
        cart = _get_cart(request)
        cart_item = get_object_or_404(CartItem, id=item_id, cart=cart)
        cart_item.delete()
        
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({
                'status': 'success',
                'message': 'Item removed from cart',
                'cart_total': cart.total_items,
                'cart_price': str(cart.total_price)
            })
        return redirect('cart:cart_detail')
    return JsonResponse({'status': 'error', 'message': 'Invalid request'}, status=400)

def update_quantity(request, item_id):
    """Update the quantity of a cart item"""
    if request.method == 'POST':
        cart = _get_cart(request)
        cart_item = get_object_or_404(CartItem, id=item_id, cart=cart)
        
        action = request.POST.get('action')
        if action == 'increase':
            cart_item.quantity += 1
            cart_item.save()
        elif action == 'decrease':
            if cart_item.quantity > 1:
                cart_item.quantity -= 1
                cart_item.save()
            else:
                cart_item.delete()
        
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({
                'status': 'success',
                'quantity': cart_item.quantity if cart_item.id else 0,
                'item_total': str(cart_item.total_price) if cart_item.id else '0',
                'cart_total': cart.total_items,
                'cart_price': str(cart.total_price)
            })
        return redirect('cart:cart_detail')
    return JsonResponse({'status': 'error', 'message': 'Invalid request'}, status=400)

def cart_detail(request):
    cart = _get_cart(request)
    return render(request, 'cart/cart_detail.html', {'cart': cart})
