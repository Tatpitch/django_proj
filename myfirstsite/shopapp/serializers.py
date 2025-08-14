from rest_framework import serializers
from rest_framework.exceptions import ValidationError

from .models import Product, Order


class ProductSerializer(serializers.ModelSerializer):
    """
    класс - сериализатор для модели Product
    """
    # Добавляем поле с валидацией
    discount = serializers.IntegerField(min_value=0, max_value=30)
    vegan_product = serializers.BooleanField(required=False, default=False)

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

    def validate(self, data):
        if data['discount'] < 0 or data['discount'] > 30:
            raise ValidationError("Скидка должна быть между 0 и 30.")
        return data

        # Метод для сохранения данных с дефолтными значениями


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

