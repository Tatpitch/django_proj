from django.urls import path
from .views import shop_index, list_products, list_orders

app_name = 'shopapp'
urlpatterns = [
    path("", shop_index, name="index"),
    path("products/", list_products, name="list_products"),
    path("orders/", list_orders, name="list_orders"),
]