from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Q
from django.utils import timezone
from orders.models import Shipment, Return
from .email_utils import send_return_decision_email


@staff_member_required
def shipment_list(request):
    """
    List all shipments with filtering and pagination.
    """
    shipments_list = Shipment.objects.select_related('order').all()
    
    # Search filtering
    query = request.GET.get('q')
    if query:
        shipments_list = shipments_list.filter(
            Q(shipment_id__icontains=query) |
            Q(tracking_number__icontains=query) |
            Q(order__id__icontains=query.replace('#', '').replace('ORD-', ''))
        )
    
    # Status filtering
    status = request.GET.get('status')
    if status and status != 'all':
        if status == 'exception':
            shipments_list = shipments_list.filter(status='failed')
        else:
            shipments_list = shipments_list.filter(status=status)
    
    # Date Range filtering
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')
    if start_date:
        shipments_list = shipments_list.filter(date_shipped__date__gte=start_date)
    if end_date:
        shipments_list = shipments_list.filter(date_shipped__date__lte=end_date)
    
    # Pagination
    paginator = Paginator(shipments_list, 20)
    page = request.GET.get('page')
    try:
        shipments = paginator.page(page)
    except PageNotAnInteger:
        shipments = paginator.page(1)
    except EmptyPage:
        shipments = paginator.page(paginator.num_pages)
    
    context = {
        'shipments': shipments,
        'page_obj': shipments,
        'is_paginated': shipments.has_other_pages(),
        'page_title': 'Shipments Tracking'
    }
    return render(request, 'dashboard/shipment_list.html', context)


@staff_member_required
def return_list(request):
    """
    List all returns with tab-based status filtering.
    """
    returns_list = Return.objects.select_related('order', 'item__product').all()
    
    # Tab-based status filtering
    status = request.GET.get('status', 'pending')
    active_tab = status
    
    if status and status != 'all':
        returns_list = returns_list.filter(status=status)
    
    # Search filtering
    query = request.GET.get('q')
    if query:
        returns_list = returns_list.filter(
            Q(return_id__icontains=query) |
            Q(order__id__icontains=query.replace('#', '').replace('ORD-', ''))
        )
    
    # Pagination
    paginator = Paginator(returns_list, 20)
    page = request.GET.get('page')
    try:
        returns = paginator.page(page)
    except PageNotAnInteger:
        returns = paginator.page(1)
    except EmptyPage:
        returns = paginator.page(paginator.num_pages)
    
    context = {
        'returns': returns,
        'page_obj': returns,
        'is_paginated': returns.has_other_pages(),
        'active_tab': active_tab,
        'page_title': 'Returns (RMA) Management'
    }
    return render(request, 'dashboard/return_list.html', context)


@staff_member_required
def process_return(request, return_id):
    """
    Handle return processing actions (approve/refund/reject).
    Returns JSON for AJAX handling.
    """
    if request.method != 'POST':
        return JsonResponse({'success': False, 'message': 'Invalid request method'}, status=405)
    
    return_obj = get_object_or_404(Return, id=return_id)
    action = request.POST.get('action')
    
    if action == 'approve':
        return_obj.status = 'approved'
        return_obj.processed_date = timezone.now()
        return_obj.processed_by = request.user
        return_obj.save()
        
        # Send email notification
        send_return_decision_email(return_obj, 'approved')
        
        return JsonResponse({
            'success': True,
            'message': f'Return {return_obj.return_id} approved successfully.'
        })
    
    elif action == 'refund':
        return_obj.status = 'completed'
        return_obj.processed_date = timezone.now()
        return_obj.processed_by = request.user
        return_obj.staff_response = 'Refund processed immediately.'
        return_obj.save()
        
        # TODO: Integrate with payment gateway for actual refund
        # send_refund_to_gateway(return_obj.order)
        
        # Send email notification
        send_return_decision_email(return_obj, 'refunded')
        
        return JsonResponse({
            'success': True,
            'message': f'Return {return_obj.return_id} refunded and completed.'
        })
    
    elif action == 'reject':
        rejection_reason = request.POST.get('rejection_reason', '')
        
        if not rejection_reason:
            return JsonResponse({
                'success': False,
                'message': 'Rejection reason is required.'
            }, status=400)
        
        return_obj.status = 'rejected'
        return_obj.processed_date = timezone.now()
        return_obj.processed_by = request.user
        return_obj.staff_response = rejection_reason
        return_obj.save()
        
        # Send email notification
        send_return_decision_email(return_obj, 'rejected', rejection_reason)
        
        return JsonResponse({
            'success': True,
            'message': f'Return {return_obj.return_id} rejected.'
        })
    
    else:
        return JsonResponse({
            'success': False,
            'message': 'Invalid action specified.'
        }, status=400)
