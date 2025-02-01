from django.urls import path
from .views import shop_index, list_products

app_name = 'shopapp'
urlpatterns = [
    path("", shop_index, name="index"),
    path("products/", list_products, name="list_products"),
]