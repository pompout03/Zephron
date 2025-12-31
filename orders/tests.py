from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from products.models import Product, Category
from orders.models import Order, OrderItem
from decimal import Decimal

class OrderManagementTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='password123')
        self.staff_user = User.objects.create_superuser(username='staffuser', email='staff@test.com', password='password123')
        self.client = Client()
        
        self.category = Category.objects.create(name='Electronics', slug='electronics')
        self.product = Product.objects.create(
            category=self.category,
            name='Test Product',
            regular_price=Decimal('99.99'),
            stock=10
        )
        
        self.order = Order.objects.create(
            first_name='John',
            last_name='Doe',
            email='john@example.com',
            address='123 Main St',
            postal_code='12345',
            city='New York',
            paid=True,
            status='pending'
        )
        self.order_item = OrderItem.objects.create(
            order=self.order,
            product=self.product,
            price=self.product.regular_price,
            quantity=1
        )

    def test_order_model(self):
        self.assertEqual(str(self.order), f'Order {self.order.id}')
        self.assertEqual(self.order.get_total_cost(), Decimal('99.99'))

    def test_order_list_view_staff_required(self):
        # Test anonymous access
        response = self.client.get(reverse('dashboard:order_list'))
        self.assertEqual(response.status_code, 302) # Redirect to login
        
        # Test non-staff access
        self.client.login(username='testuser', password='password123')
        response = self.client.get(reverse('dashboard:order_list'))
        self.assertEqual(response.status_code, 302)
        
        # Test staff access
        self.client.login(username='staffuser', password='password123')
        response = self.client.get(reverse('dashboard:order_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'John Doe')

    def test_order_detail_view_staff_required(self):
        self.client.login(username='staffuser', password='password123')
        response = self.client.get(reverse('dashboard:order_detail', args=[self.order.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Product')

    def test_order_status_update(self):
        self.client.login(username='staffuser', password='password123')
        response = self.client.post(reverse('dashboard:order_detail', args=[self.order.id]), {
            'status': 'processing'
        })
        self.assertEqual(response.status_code, 302) # Redirect back to detail
        self.order.refresh_from_db()
        self.assertEqual(self.order.status, 'processing')
