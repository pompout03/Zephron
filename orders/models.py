from django.db import models
from django.conf import settings
from products.models import Product

class Order(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True, default='')
    
    # Shipping Address
    address = models.CharField(max_length=250)
    postal_code = models.CharField(max_length=20)
    city = models.CharField(max_length=100)
    
    # Billing Address
    billing_address = models.CharField(max_length=250, blank=True, default='')
    billing_postal_code = models.CharField(max_length=20, blank=True, default='')
    billing_city = models.CharField(max_length=100, blank=True, default='')
    
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    paid = models.BooleanField(default=False)
    
    # Invoice tracking
    invoice_number = models.CharField(max_length=50, blank=True, default='')
    invoice_generated = models.BooleanField(default=False)
    
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('ready_to_ship', 'Ready to Ship'),
        ('shipped', 'Shipped'),
        ('delivered', 'Delivered'),
        ('returned', 'Returned'),
        ('cancelled', 'Cancelled'),
    )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', null=True, blank=True)
    
    # New fields for detail view
    payment_method = models.CharField(max_length=100, blank=True, default='Paystack')
    payment_id = models.CharField(max_length=100, blank=True, default='')
    staff_notes = models.TextField(blank=True, default='')

    class Meta:
        ordering = ('-created',)

    def __str__(self):
        return f'Order {self.id}'

    def get_total_cost(self):
        return sum(item.get_cost() for item in self.items.all())
    
    def generate_invoice_number(self):
        """Generate a unique invoice number if not already set"""
        if not self.invoice_number:
            from datetime import datetime
            timestamp = datetime.now().strftime('%Y%m%d')
            self.invoice_number = f'INV-{timestamp}-{self.id:05d}'
            self.save()
        return self.invoice_number


class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, related_name='order_items', on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return str(self.id)

    def get_cost(self):
        return self.price * self.quantity


class OrderStatusHistory(models.Model):
    """Track order status changes for timeline display"""
    order = models.ForeignKey(Order, related_name='status_history', on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=Order.STATUS_CHOICES)
    notes = models.TextField(blank=True, default='')
    changed_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    created = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ('-created',)
        verbose_name_plural = 'Order Status Histories'
    
    def __str__(self):
        return f'{self.order} - {self.get_status_display()} at {self.created}'


class Shipment(models.Model):
    """Track physical packages leaving the warehouse"""
    STATUS_CHOICES = (
        ('in_transit', 'In Transit'),
        ('out_for_delivery', 'Out for Delivery'),
        ('delivered', 'Delivered'),
        ('failed', 'Failed Delivery'),
    )
    
    order = models.ForeignKey(Order, related_name='shipments', on_delete=models.CASCADE)
    shipment_id = models.CharField(max_length=50, unique=True, blank=True)
    carrier = models.CharField(max_length=100, default='DHL')
    tracking_number = models.CharField(max_length=100, blank=True, default='')
    tracking_url = models.URLField(blank=True, default='')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='in_transit')
    date_shipped = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True, default='')
    
    class Meta:
        ordering = ('-date_shipped',)
    
    def __str__(self):
        return f'{self.shipment_id} - Order {self.order.id}'
    
    def save(self, *args, **kwargs):
        if not self.shipment_id:
            from datetime import datetime
            count = Shipment.objects.count() + 1
            self.shipment_id = f'SHP-{count:04d}'
        super().save(*args, **kwargs)


class Return(models.Model):
    """Manage customer return requests (RMA)"""
    REASON_CHOICES = (
        ('damaged', 'Damaged'),
        ('wrong_size', 'Wrong Size'),
        ('not_as_described', 'Not As Described'),
        ('defective', 'Defective'),
        ('changed_mind', 'Changed Mind'),
        ('other', 'Other'),
    )
    
    STATUS_CHOICES = (
        ('pending', 'Pending Request'),
        ('approved', 'Approved - Awaiting Return'),
        ('rejected', 'Rejected'),
        ('completed', 'Completed'),
    )
    
    order = models.ForeignKey(Order, related_name='returns', on_delete=models.CASCADE)
    return_id = models.CharField(max_length=50, unique=True, blank=True)
    item = models.ForeignKey('OrderItem', on_delete=models.CASCADE)
    reason = models.CharField(max_length=20, choices=REASON_CHOICES, default='other')
    customer_note = models.TextField(blank=True, default='')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    staff_response = models.TextField(blank=True, default='')
    created = models.DateTimeField(auto_now_add=True)
    processed_date = models.DateTimeField(null=True, blank=True)
    processed_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    
    class Meta:
        ordering = ('-created',)
    
    def __str__(self):
        return f'{self.return_id} - Order {self.order.id}'
    
    def save(self, *args, **kwargs):
        if not self.return_id:
            count = Return.objects.count() + 1
            self.return_id = f'RMA-{count:03d}'
        super().save(*args, **kwargs)
