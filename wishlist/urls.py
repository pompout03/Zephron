from django.urls import path
from . import views

app_name = 'wishlist'

urlpatterns = [
    path('toggle/<int:product_id>/', views.toggle_wishlist, name='toggle'),
    path('my-wishlist/', views.bucket_list, name='my_wishlist'),
]
