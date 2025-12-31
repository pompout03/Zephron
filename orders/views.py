from django.shortcuts import render, redirect

from .models import OrderItem, Order
from .forms import OrderCreateForm
from cart.models import Cart
from django.db import transaction

def order_create(request):
    cart_id = request.session.get('cart_id')
    cart = None
    if cart_id:
        try:
            cart = Cart.objects.get(id=cart_id)
        except Cart.DoesNotExist:
            pass
    
    if not cart or not cart.items.exists():
        return redirect('shop') # Redirect to shop if cart is empty

    if request.method == 'POST':
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                order = form.save(commit=False)
                if request.user.is_authenticated:
                    order.user = request.user
                order.save()
                
                for item in cart.items.all():
                    OrderItem.objects.create(
                        order=order,
                        product=item.product,
                        price=item.product.price,
                        quantity=item.quantity
                    )
                
                # Clear the cart
                cart.delete()
                del request.session['cart_id']
                
                return render(request, 'orders/order_created.html', {'order': order})
    else:
        form = OrderCreateForm()
        
    return render(request, 'orders/checkout.html', {'cart': cart, 'form': form})

from django.contrib.auth.decorators import login_required

@login_required
def order_list(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'orders/order_list.html', {'orders': orders})
