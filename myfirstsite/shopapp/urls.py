from django.urls import path
from .views import shop_index, list_products, list_orders, create_product, create_order

app_name = 'shopapp'
urlpatterns = [
    path("", shop_index, name="index"),
    path("products/", list_products, name="products_list"),
    path("orders/", list_orders, name="orders_list"),
    path("products/create/", create_product, name="product_create"),
    path("orders/create/", create_order, name="order_create"),
]