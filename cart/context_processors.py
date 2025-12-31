from cart.models import Cart

def cart_count(request):
    """Add cart item count to all templates"""
    count = 0
    cart_id = request.session.get('cart_id')
    cart = None
    
    if cart_id:
        try:
            cart = Cart.objects.get(id=cart_id)
        except Cart.DoesNotExist:
            pass
            
    # Fallback: if user is logged in, check for their last cart
    if not cart and request.user.is_authenticated:
        # Prioritize carts with items
        cart = Cart.objects.filter(user=request.user, items__isnull=False).distinct().order_by('-updated_at').first()
        if not cart:
            cart = Cart.objects.filter(user=request.user).order_by('-updated_at').first()
        
    if cart:
        count = cart.total_items

    return {'cart_count': count}
