from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.http import JsonResponse
from products.models import Category
from django.db.models import Count

@staff_member_required
def category_list(request):
    """
    Display all categories with hierarchy and handle category creation.
    """
    # Get all categories with product counts
    categories = Category.objects.annotate(
        product_count=Count('products')
    ).select_related('parent').order_by('name')
    
    # Handle category creation via POST
    if request.method == 'POST':
        name = request.POST.get('name')
        parent_id = request.POST.get('parent')
        description = request.POST.get('description', '')
        icon = request.FILES.get('icon')
        
        if name:
            category = Category(
                name=name,
                description=description
            )
            
            if parent_id:
                try:
                    category.parent = Category.objects.get(id=parent_id)
                except Category.DoesNotExist:
                    pass
            
            if icon:
                category.icon = icon
            
            category.save()
            messages.success(request, f'Category "{name}" created successfully!')
            return redirect('dashboard:category_list')
        else:
            messages.error(request, 'Category name is required.')
    
    # Get root categories for parent dropdown
    root_categories = Category.objects.filter(parent__isnull=True)
    
    context = {
        'categories': categories,
        'root_categories': root_categories,
        'page_title': 'Category Management'
    }
    return render(request, 'dashboard/category_list.html', context)

@staff_member_required
def category_update(request, pk):
    """
    Update an existing category.
    """
    category = get_object_or_404(Category, pk=pk)
    
    if request.method == 'POST':
        category.name = request.POST.get('name', category.name)
        category.description = request.POST.get('description', '')
        
        parent_id = request.POST.get('parent')
        if parent_id:
            try:
                parent = Category.objects.get(id=parent_id)
                # Prevent circular reference
                if parent.id != category.id and category not in parent.get_ancestors():
                    category.parent = parent
            except Category.DoesNotExist:
                pass
        else:
            category.parent = None
        
        if 'icon' in request.FILES:
            category.icon = request.FILES['icon']
        
        category.save()
        messages.success(request, f'Category "{category.name}" updated successfully!')
        return redirect('dashboard:category_list')
    
    # For GET requests, return JSON data for AJAX editing
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'id': category.id,
            'name': category.name,
            'slug': category.slug,
            'description': category.description,
            'parent_id': category.parent.id if category.parent else None,
        })
    
    return redirect('dashboard:category_list')

@staff_member_required
def category_delete(request, pk):
    """
    Delete a category.
    """
    category = get_object_or_404(Category, pk=pk)
    
    if request.method == 'POST':
        category_name = category.name
        category.delete()
        messages.success(request, f'Category "{category_name}" deleted successfully!')
        return redirect('dashboard:category_list')
    
    return redirect('dashboard:category_list')

# Helper method for Category model (add this to models.py if needed)
def get_ancestors(self):
    """Get all ancestor categories"""
    ancestors = []
    current = self.parent
    while current:
        ancestors.append(current)
        current = current.parent
    return ancestors

# Monkey patch the method if not in model
if not hasattr(Category, 'get_ancestors'):
    Category.get_ancestors = get_ancestors
