from rest_framework import serializers
from .models import Product


class ProductSerializer(serializers.ModelSerializer):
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