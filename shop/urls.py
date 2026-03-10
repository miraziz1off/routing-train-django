from django.urls import path
from . import views

app_name = 'shop'

urlpatterns = [
    path('products/', views.products, name='products'),
    path('product_detail/', views.product_detail, name='product_detail'),
    path('cart/', views.cart, name='cart'),
]