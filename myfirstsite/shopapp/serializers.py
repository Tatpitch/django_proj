from rest_framework import serializers
from .models import Product, Order


class ProductSerializer(serializers.ModelSerializer):
    """
    класс - сериализатор для модели Product
    """
    class Meta:
        model = Product
        fields = ("pk",
                  "name",
                  "description",
                  "discount",
                  "price",
                  "create_at",
                  "vegan_product",
                  "archived",
                  "create_by")



class OrderSerializer(serializers.ModelSerializer):
    """
        класс - сериализатор для модели Order
    """
    class Meta:
        model = Order
        fields = ("delivery_address",
                  "promocode",
                  "create_at",
                  "user",
                  "products")

