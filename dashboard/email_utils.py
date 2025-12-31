from django.core.mail import send_mail
from django.conf import settings
from django.template.loader import render_to_string


def send_order_status_email(order, custom_message=''):
    """Send an email notification when order status changes"""
    subject = f'Order #{order.id} Status Update - {order.get_status_display()}'
    
    # Create email context
    context = {
        'order': order,
        'custom_message': custom_message,
        'site_name': 'Zephron',
    }
    
    # Simple text email (can be enhanced with HTML template later)
    message = f"""
    Dear {order.first_name} {order.last_name},

    Your order #{order.id} status has been updated to: {order.get_status_display()}
    
    {custom_message if custom_message else ''}
    
    Order Details:
    - Order ID: #{order.id}
    - Total: ${order.get_total_cost()}
    - Status: {order.get_status_display()}
    
    Thank you for shopping with Zephron!
    
    Best regards,
    The Zephron Team
    """
    
    try:
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL if hasattr(settings, 'DEFAULT_FROM_EMAIL') else 'noreply@zephron.com',
            [order.email],
            fail_silently=False,
        )
        return True
    except Exception as e:
        print(f"Error sending email: {e}")
        return False


def send_invoice_email(order):
    """Send invoice to customer"""
    subject = f'Invoice for Order #{order.id}'
    
    message = f"""
    Dear {order.first_name} {order.last_name},

    Thank you for your order! Please find your invoice details below:
    
    Invoice Number: {order.invoice_number or order.generate_invoice_number()}
    Order ID: #{order.id}
    Total Amount: ${order.get_total_cost()}
    
    You can view your order details in your account dashboard.
    
    Thank you for shopping with Zephron!
    
    Best regards,
    The Zephron Team
    """
    
    try:
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL if hasattr(settings, 'DEFAULT_FROM_EMAIL') else 'noreply@zephron.com',
            [order.email],
            fail_silently=False,
        )
        return True
    except Exception as e:
        print(f"Error sending invoice email: {e}")
        return False


def send_return_decision_email(return_obj, decision, rejection_reason=''):
    """Send email notification for return decision"""
    order = return_obj.order
    subject = f'Return Request {return_obj.return_id} - {decision.title()}'
    
    if decision == 'approved':
        message = f"""
        Dear {order.first_name} {order.last_name},
        
        Your return request {return_obj.return_id} has been APPROVED.
        
        Please ship the item back to our warehouse within 7 days.
        
        Return Details:
        - Return ID: {return_obj.return_id}
        - Order ID: #{order.id}
        - Item: {return_obj.item.product.name}
        - Reason: {return_obj.get_reason_display()}
        
        Thank you,
        The Zephron Team
        """
    elif decision == 'refunded':
        message = f"""
        Dear {order.first_name} {order.last_name},
        
        Your return request {return_obj.return_id} has been processed and refunded.
        
        The refund will appear in your account within 5-7 business days.
        
        Return Details:
        - Return ID: {return_obj.return_id}
        - Order ID: #{order.id}
        - Refund Amount: ${return_obj.item.get_cost()}
        
        Thank you,
        The Zephron Team
        """
    else:  # rejected
        message = f"""
        Dear {order.first_name} {order.last_name},
        
        We regret to inform you that your return request {return_obj.return_id} has been REJECTED.
        
        Reason: {rejection_reason}
        
        If you have any questions, please contact our customer support.
        
        Thank you,
        The Zephron Team
        """
    
    try:
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL if hasattr(settings, 'DEFAULT_FROM_EMAIL') else 'noreply@zephron.com',
            [order.email],
            fail_silently=False,
        )
        return True
    except Exception as e:
        print(f"Error sending return decision email: {e}")
        return False
