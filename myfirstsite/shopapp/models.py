from django.db import models
from django.urls import reverse
from django.utils.translation import gettext_lazy as _
from django.contrib.auth.models import User


class Product(models.Model):
    '''
    Класс, описывающий свойства продукта
    '''
    class Meta:
        ordering = ["price"]
        verbose_name = _('Product')
        verbose_name_plural = _('Products')
    name = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)
    price = models.DecimalField(default=0, max_digits=8,decimal_places=2)
    discount = models.PositiveSmallIntegerField(default=0)
    create_at = models.DateTimeField(auto_now_add=True)
    vegan_product = models.BooleanField(default=False)
    archived = models.BooleanField(default=False)
    create_by = models.ForeignKey(User, on_delete=models.PROTECT)

    def get_absolute_url(self):
        return reverse("shopapp:product_details", kwargs={"pk": self.pk})



    def __str__(self) -> str:
        return f"Product (id={self.id}, name={self.name}, created_by={self.create_by})"


class Order(models.Model):
    '''
        Класс, описывающий свойства заказа
        '''
    class Mets:
        verbose_name = _('Order')
        verbose_name_plural = _('Orders')
    delivery_address = models.TextField(null=True, blank=True)
    promocode = models.CharField(max_length=20, null=False, blank=True)
    create_at = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.PROTECT)
    products = models.ManyToManyField(Product, related_name="orders")
