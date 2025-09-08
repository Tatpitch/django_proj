from django import forms
from .models import Product, Order


class ProductForm(forms.ModelForm):
    """
    Класс формы для добавленния нового родукта в БД
    """
    class Meta:
        model = Product
        fields = "name", "price", "description", "discount", "vegan_product"



class OrderForm(forms.ModelForm):
    """
        Класс формы для добавленния нового заказа в БД (выбор заказчика и продуктов из спска)
        """
    class Meta:
        model = Order
        fields = "delivery_address", "promocode", "user", "products"


class OrdersCSVImportForm(forms.Form):
    csv_file = forms.FileField(label="Файл заказов")