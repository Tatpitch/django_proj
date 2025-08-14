from django.shortcuts import render, redirect, reverse
from django.http import HttpRequest, HttpResponse, HttpResponseRedirect, HttpResponseForbidden, JsonResponse
from django.urls import reverse_lazy
from django.views.generic import (
    TemplateView,
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
    )
from django.contrib.auth.mixins import PermissionRequiredMixin, UserPassesTestMixin
from django.contrib.auth.decorators import user_passes_test
from rest_framework.viewsets import ModelViewSet
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from timeit import default_timer
from .models import Product, Order
from .serializers import ProductSerializer, OrderSerializer
from .forms import ProductForm, OrderForm


def shop_index(request: HttpRequest):
    """
    функция для отображения запроса /shop
    :param request: HttpRequest
    :return: HttpResponse
    """
    products = [
        {'name': 'milk', 'price': 200},
        {'name': 'bread', 'price': 100},
        {'name': 'eggs', 'price': 150},
        {'name': 'butter','price': 300},
        {'name': 'cheese', 'price': 1000},
    ]
    context = {"time_running": default_timer(), "products": products}
    return render(request, "shopapp/shop-index.html", context=context)


class ProductsListView(ListView):
    """
    Класс для вывода списка всех неархивированных продуктов из БД
    """
    template_name = "shopapp/products-list.html"
    queryset = Product.objects.filter(archived=False)
    context_object_name = "products"


class ProductDetailView(DetailView):
    """
    Класс для отображения детальной информации о выбранном продукте
    """
    template_name = "shopapp/product-details.html"
    model = Product
    context_object_name = "product"


class ProductCreateView(PermissionRequiredMixin, CreateView):
    """
    Класс для создания нового продукта
    """
    permission_required = "shopapp.add_product"
    model = Product
    # поля, которые заполнят пользователь
    fields = "name", "price", "description", "discount"
    success_url = reverse_lazy("shopapp:products_list")
    def form_valid(self, form):
        form.instance.create_by = self.request.user   # связать создаваемый продукт с текущим пользователем
        return super().form_valid(form)


class ProductUpdateView(UserPassesTestMixin, UpdateView):
    """
    Класс для изменения выбранного продукта
    """
    model = Product
    fields = "name", "price", "description", "discount"
    template_name_suffix = "_update_form"
    def test_func(self):
        obj = self.get_object()
        user = self.request.user
        if user.is_superuser:
            return True
        return user.has_perm("shopapp.change_product") and obj.create_by == user

    def get_success_url(self):
        return reverse(
            "shopapp:product_details",
            kwargs={"pk": self.object.pk}
        )


class ProductDeleteView(DeleteView):
    """
    Класс дла архивирования продукта
    """
    model = Product
    success_url = reverse_lazy("shopapp:products_list")
    def form_valid(self, form):
        success_url = self.get_success_url()
        self.object.archived = True
        self.object.save()
        return HttpResponseRedirect(success_url)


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


class OrdersListView(ListView):
    """
    Класс для отображения списка заказов
    """
    queryset = (
        Order.objects
        .select_related("user")
        .prefetch_related("products")
    )


class OrderDetailView(DetailView):
    """
    Класс для отображения деталей выбранного заказа
    """
    queryset = (
        Order.objects
        .select_related("user")
        .prefetch_related("products")
    )


class OrderUpdateView(UpdateView):
    """
    Класс для изменения выбранного заказа
    """
    # model = Order
    queryset = (
        Order.objects
        .select_related("user")
        .prefetch_related("products")
    )
    fields = "delivery_address", "promocode", "user", "products"
    template_name_suffix = "_update_form"
    def get_success_url(self):
        return reverse(
            "shopapp:order_details",
            kwargs={"pk": self.object.pk}
        )


class OrderCreateView(CreateView):
    """
     Класс для создания нового заказа из заполненной на странице формы
    """
    model = Order
    fields = "delivery_address", "promocode", "user", "products"
    success_url = reverse_lazy("shopapp:orders_list")


class OrderDeleteView(DeleteView):
    """
    Класс дла удаления выбранного заказа
    """
    model = Order
    success_url = reverse_lazy("shopapp:orders_list")


@user_passes_test(lambda us: us.is_staff)
def export_info_orders_to_json(request: HttpRequest) -> JsonResponse:
    orders = Order.objects.prefetch_related('products').all()
    orders_data = []
    for order in orders:
        orders_data.append(
            {
                "pk": order.pk,
                "delivery_address": order.delivery_address,
                "promocode": order.promocode or "",
                "user": order.user.pk,
                "products": list(order.products.values_list("pk", flat=True))
            }
        )
    return JsonResponse({"orders": orders_data}, status=200)

