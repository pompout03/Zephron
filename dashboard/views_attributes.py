from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.http import JsonResponse
from products.models import Attribute, AttributeTerm

@staff_member_required
def attribute_list(request):
    """
    Display all attributes with term counts.
    """
    attributes = Attribute.objects.all()
    
    # Handle attribute creation
    if request.method == 'POST':
        name = request.POST.get('name')
        attr_type = request.POST.get('type', 'select')
        
        if name:
            attribute = Attribute(name=name, type=attr_type)
            attribute.save()
            messages.success(request, f'Attribute "{name}" created successfully!')
            return redirect('dashboard:attribute_list')
        else:
            messages.error(request, 'Attribute name is required.')
    
    context = {
        'attributes': attributes,
        'page_title': 'Attribute Management'
    }
    return render(request, 'dashboard/attribute_list.html', context)

@staff_member_required
def attribute_create(request):
    """
    Create a new attribute.
    """
    if request.method == 'POST':
        name = request.POST.get('name')
        attr_type = request.POST.get('type', 'select')
        
        if name:
            attribute = Attribute(name=name, type=attr_type)
            attribute.save()
            messages.success(request, f'Attribute "{name}" created successfully!')
            return redirect('dashboard:attribute_list')
        else:
            messages.error(request, 'Attribute name is required.')
    
    return redirect('dashboard:attribute_list')

@staff_member_required
def attribute_update(request, pk):
    """
    Update an existing attribute.
    """
    attribute = get_object_or_404(Attribute, pk=pk)
    
    if request.method == 'POST':
        attribute.name = request.POST.get('name', attribute.name)
        attribute.type = request.POST.get('type', attribute.type)
        attribute.save()
        messages.success(request, f'Attribute "{attribute.name}" updated successfully!')
        return redirect('dashboard:attribute_list')
    
    return redirect('dashboard:attribute_list')

@staff_member_required
def attribute_delete(request, pk):
    """
    Delete an attribute.
    """
    attribute = get_object_or_404(Attribute, pk=pk)
    
    if request.method == 'POST':
        attribute_name = attribute.name
        attribute.delete()
        messages.success(request, f'Attribute "{attribute_name}" deleted successfully!')
        return redirect('dashboard:attribute_list')
    
    return redirect('dashboard:attribute_list')

@staff_member_required
def attribute_terms(request, attribute_id):
    """
    Manage terms for a specific attribute.
    """
    attribute = get_object_or_404(Attribute, pk=attribute_id)
    terms = attribute.terms.all()
    
    context = {
        'attribute': attribute,
        'terms': terms,
        'page_title': f'{attribute.name} Terms'
    }
    return render(request, 'dashboard/attribute_terms.html', context)

@staff_member_required
def term_create(request, attribute_id):
    """
    Create a new term for an attribute.
    """
    attribute = get_object_or_404(Attribute, pk=attribute_id)
    
    if request.method == 'POST':
        name = request.POST.get('name')
        color_value = request.POST.get('color_value', '')
        order = request.POST.get('order', 0)
        
        if name:
            term = AttributeTerm(
                attribute=attribute,
                name=name,
                color_value=color_value,
                order=int(order) if order else 0
            )
            term.save()
            messages.success(request, f'Term "{name}" added successfully!')
        else:
            messages.error(request, 'Term name is required.')
    
    return redirect('dashboard:attribute_terms', attribute_id=attribute_id)

@staff_member_required
def term_update(request, attribute_id, pk):
    """
    Update an existing term.
    """
    term = get_object_or_404(AttributeTerm, pk=pk, attribute_id=attribute_id)
    
    if request.method == 'POST':
        term.name = request.POST.get('name', term.name)
        term.color_value = request.POST.get('color_value', '')
        term.order = int(request.POST.get('order', 0))
        term.save()
        messages.success(request, f'Term "{term.name}" updated successfully!')
    
    return redirect('dashboard:attribute_terms', attribute_id=attribute_id)

@staff_member_required
def term_delete(request, attribute_id, pk):
    """
    Delete a term.
    """
    term = get_object_or_404(AttributeTerm, pk=pk, attribute_id=attribute_id)
    
    if request.method == 'POST':
        term_name = term.name
        term.delete()
        messages.success(request, f'Term "{term_name}" deleted successfully!')
    
    return redirect('dashboard:attribute_terms', attribute_id=attribute_id)
