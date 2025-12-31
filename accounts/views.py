from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('shop')
    else:
        form = UserCreationForm()
    
    # Add styling to form fields manually or via widget updates if needed
    # For quick proto, we render with crisp-forms or manual loop
    return render(request, 'registration/register.html', {'form': form})


@login_required
def profile(request):
    """User profile page showing account information."""
    from orders.models import Order
    
    orders = Order.objects.filter(email=request.user.email).order_by('-created')[:5]
    
    context = {
        'user': request.user,
        'recent_orders': orders,
    }
    return render(request, 'registration/profile.html', context)
