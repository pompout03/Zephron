from .models import Category

def global_categories(request):
    return {
        'global_categories': Category.objects.all()
    }
