from django.urls import path
from .views import (shop_index,
                    ProductsListView,
                    ProductDetailView,
                    list_orders,
                    ProductCreateView,
                    ProductUpdateView,
                    create_order)

app_name = 'shopapp'
urlpatterns = [
    path("", shop_index, name="index"),
    path("products/", ProductsListView.as_view(), name="products_list"),
    path("products/create/", ProductCreateView.as_view(), name="product_create"),
    path("products/<int:pk>/", ProductDetailView.as_view(), name="product_details"),
    path("products/update/<int:pk>/", ProductUpdateView.as_view(), name="product_update"),
    path("orders/", list_orders, name="orders_list"),
    path("orders/create/", create_order, name="order_create"),
]