from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (shop_index,
                    ProductsListView,
                    ProductDetailView,
                    ProductCreateView,
                    ProductUpdateView,
                    ProductDeleteView,
                    LatestProductsFeed,
                    OrdersListView,
                    OrderCreateView,
                    OrderDetailView,
                    OrderUpdateView,
                    OrderDeleteView,
                    UserOrdersListView,
                    UserOrdersExportView,
                    export_info_orders_to_json,
                    )
from .api import  (ProductViewSet,
                   OrderViewSet)

app_name = 'shopapp'
routers = DefaultRouter()
routers.register("products", ProductViewSet)
routers.register("orders", OrderViewSet)
urlpatterns = [
    path("", shop_index, name="index"),
    path("products/", ProductsListView.as_view(), name="products_list"),
    path("products/create/", ProductCreateView.as_view(), name="product_create"),
    path("products/<int:pk>/", ProductDetailView.as_view(), name="product_details"),
    path("products/update/<int:pk>/", ProductUpdateView.as_view(), name="product_update"),
    path("products/<int:pk>/delete/", ProductDeleteView.as_view(), name="product_delete"),
    path("products/latest/feed/", LatestProductsFeed(), name="products_feed"),
    path("api/", include(routers.urls)),
    path("orders/", OrdersListView.as_view(), name="orders_list"),
    path("orders/create/", OrderCreateView.as_view(), name="order_create"),
    path("orders/<int:pk>/", OrderDetailView.as_view(), name="order_details"),
    path("orders/update/<int:pk>/", OrderUpdateView.as_view(), name="order_update"),
    path("orders/<int:pk>/delete/", OrderDeleteView.as_view(), name="order_delete"),
    path("users/<int:user_id>/orders/", UserOrdersListView.as_view(), name="user_orders_list"),
    path("users/<int:user_id>/orders/export", UserOrdersExportView.as_view(), name="user_orders_export"),
    path("orders/get", export_info_orders_to_json, name="orders_get"),
    ]