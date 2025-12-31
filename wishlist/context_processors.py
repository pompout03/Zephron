from wishlist.models import Wishlist

def wishlist_count(request):
    """Add wishlist count to all templates"""
    count = 0
    if request.user.is_authenticated:
        try:
            wishlist = Wishlist.objects.get(user=request.user)
            count = wishlist.products.count()
        except Wishlist.DoesNotExist:
            count = 0
    return {'wishlist_count': count}
