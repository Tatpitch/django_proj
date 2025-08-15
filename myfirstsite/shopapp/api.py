from rest_framework.viewsets import ModelViewSet
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .serializers import ProductSerializer, OrderSerializer
from .models import Product, Order


class ProductViewSet(ModelViewSet):
    """
    Класс для просмиотра модели Product в Django REST framework
    """
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filter_backends = [
        SearchFilter,
        OrderingFilter,
    ]
    search_fields = ["name", "description",]
    filterset_fields = [
        "name",
        "description",
        "price",
        "discount",
        "archived",
    ]
    ordering_fields = [
        "name",
        "price",
        "discount",
    ]


class OrderViewSet(ModelViewSet):
    """
        Класс для просмиотра модели Order в Django REST framework
    """
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

    filter_backends = [
        DjangoFilterBackend,
        OrderingFilter,
    ]
    filterset_fields = [
        "user",
        "create_at",
        "promocode",
        "delivery_address",
    ]
    ordering_fields = [
        "user",
        "create_at",
        "promocode",
    ]
