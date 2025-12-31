from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.contrib import messages
from django.http import HttpResponse
from django.db.models import Q
from orders.models import Order, OrderItem, OrderStatusHistory
from .pdf_utils import generate_invoice_pdf, generate_packing_slip_pdf
from .email_utils import send_order_status_email, send_invoice_email

@staff_member_required
def order_list(request):
    """
    List all orders in the dashboard with tabbed filtering and pagination.
    """
    orders_list = Order.objects.all().order_by('-created')
    
    # Tab-based status filtering (User requested specific tabs)
    status = request.GET.get('status', 'all')
    active_tab = status
    
    if status and status != 'all':
        orders_list = orders_list.filter(status=status)
    
    # Search filtering
    query = request.GET.get('q')
    if query:
        orders_list = orders_list.filter(
            Q(email__icontains=query) | 
            Q(first_name__icontains=query) | 
            Q(last_name__icontains=query) |
            Q(id__icontains=query.replace('#', '').replace('ORD-', ''))
        )

    # Pagination
    paginator = Paginator(orders_list, 20)
    page = request.GET.get('page')
    try:
        orders = paginator.page(page)
    except PageNotAnInteger:
        orders = paginator.page(1)
    except EmptyPage:
        orders = paginator.page(paginator.num_pages)

    context = {
        'orders': orders,
        'page_obj': orders,
        'is_paginated': orders.has_other_pages(),
        'active_tab': active_tab,
        'page_title': 'Order Management'
    }
    return render(request, 'dashboard/order_list.html', context)

@staff_member_required
def invoice_list(request):
    """
    List all generated invoices with status tracking.
    """
    from django.utils import timezone
    from datetime import timedelta
    from django.db.models import Case, When, Value, CharField
    
    # We only show orders that have an invoice number or are 'invoice_generated'
    invoices_list = Order.objects.filter(Q(invoice_generated=True) | ~Q(invoice_number='')).order_by('-created')
    
    # Annotate with Overdue status logic
    # Overdue if unpaid and older than 7 days
    seven_days_ago = timezone.now() - timedelta(days=7)
    
    invoices_list = invoices_list.annotate(
        payment_status=Case(
            When(paid=True, then=Value('Paid')),
            When(created__lt=seven_days_ago, then=Value('Overdue')),
            default=Value('Pending'),
            output_field=CharField(),
        )
    )

    # Search filtering
    query = request.GET.get('q')
    if query:
        invoices_list = invoices_list.filter(
            Q(invoice_number__icontains=query) | 
            Q(id__icontains=query.replace('#', '').replace('ORD-', ''))
        )

    # Pagination
    paginator = Paginator(invoices_list, 20)
    page = request.GET.get('page')
    try:
        invoices = paginator.page(page)
    except PageNotAnInteger:
        invoices = paginator.page(1)
    except EmptyPage:
        invoices = paginator.page(paginator.num_pages)

    context = {
        'invoices': invoices,
        'page_obj': invoices,
        'is_paginated': invoices.has_other_pages(),
        'page_title': 'Invoices'
    }
    return render(request, 'dashboard/invoice_list.html', context)

@staff_member_required
def order_detail(request, order_id):
    """
    Display order details with timeline and handle status updates.
    """
    order = get_object_or_404(Order, id=order_id)
    
    if request.method == 'POST':
        # Handle Status Update
        new_status = request.POST.get('status')
        if new_status and new_status in dict(Order.STATUS_CHOICES) and new_status != order.status:
            old_status = order.status
            order.status = new_status
            
            # Create status history entry
            OrderStatusHistory.objects.create(
                order=order,
                status=new_status,
                notes=f'Status changed from {dict(Order.STATUS_CHOICES).get(old_status, "Unknown")} to {order.get_status_display()}',
                changed_by=request.user
            )
            messages.success(request, f"Order status updated to {order.get_status_display()}.")

        # Handle Staff Notes Update
        if 'staff_notes' in request.POST:
            order.staff_notes = request.POST.get('staff_notes')
            messages.success(request, "Staff internal notes updated.")
            
        order.save()
        return redirect('dashboard:order_detail', order_id=order.id)
    
    # Get status history for timeline
    status_history = order.status_history.all()
    
    context = {
        'order': order,
        'status_history': status_history,
        'page_title': f'Order Details - #{order.id}'
    }
    return render(request, 'dashboard/order_detail.html', context)

@staff_member_required
def generate_invoice(request, order_id):
    """Generate and download invoice PDF"""
    order = get_object_or_404(Order, id=order_id)
    
    # Generate invoice number if not exists
    if not order.invoice_number:
        order.generate_invoice_number()
        order.invoice_generated = True
        order.save()
    
    # Generate PDF
    pdf = generate_invoice_pdf(order)
    
    # Create HTTP response
    response = HttpResponse(pdf, content_type='application/pdf')
    response['Content-Disposition'] = f'inline; filename="invoice_{order.invoice_number}.pdf"'
    
    return response

@staff_member_required
def generate_packing_slip(request, order_id):
    """Generate and download packing slip PDF"""
    order = get_object_or_404(Order, id=order_id)
    
    # Generate PDF
    pdf = generate_packing_slip_pdf(order)
    
    # Create HTTP response
    response = HttpResponse(pdf, content_type='application/pdf')
    response['Content-Disposition'] = f'inline; filename="packing_slip_order_{order.id}.pdf"'
    
    return response

@staff_member_required
def send_order_email(request, order_id):
    """Send order status update email to customer"""
    order = get_object_or_404(Order, id=order_id)
    
    if request.method == 'POST':
        custom_message = request.POST.get('message', '')
        
        # Send email
        success = send_order_status_email(order, custom_message)
        
        if success:
            messages.success(request, f"Email sent successfully to {order.email}")
        else:
            messages.error(request, "Failed to send email. Please check email configuration.")
        
        return redirect('dashboard:order_detail', order_id=order.id)
    
    # Show email form
    context = {
        'order': order,
        'page_title': f'Send Email - Order #{order.id}'
    }
    return render(request, 'dashboard/send_order_email.html', context)
