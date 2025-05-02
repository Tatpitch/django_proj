from django.shortcuts import render, redirect, reverse
from django.http import HttpRequest, HttpResponse, HttpResponseRedirect
from django.urls import reverse_lazy
from django.views.generic import (
    TemplateView,
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
    )
from timeit import default_timer
from .models import Product, Order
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


class ProductCreateView(CreateView):
    """
    Класс для создания нового продукта
    """
    model = Product
    fields = "name", "price", "description", "discount"
    success_url = reverse_lazy("shopapp:products_list")


class ProductUpdateView(UpdateView):
    """
    Класс для изменения выбранного продукта
    """
    model = Product
    fields = "name", "price", "description", "discount"
    template_name_suffix = "_update_form"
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
    # def form_valid(self, form):
    #     success_url = self.get_success_url()
    #     self.object.archived = True
    #     self.object.save()
    #     return HttpResponseRedirect(success_url)

def create_product(request: HttpRequest) -> HttpResponse:
    """
    Функция для создания нового продукта из заполненной на странице формы
    :param request: HttpRequest
    :return: HttpResponse
    """
    if request.method == "POST":
        # новый экземпляр формы при post запосе. Заполняется данными из запроса (заполненной формы)
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            url = reverse("shopapp:products_list")
            return redirect(url)
    else:
        form = ProductForm()
        context = {
            "form": form,
        }
        return render(request, "shopapp/create-product.html", context=context)


def list_orders(request: HttpRequest):
    """
            функция для отображения запроса /orders
            :param request: HttpRequest
            :return: HttpResponse
            """
    context = {"orders": Order.objects.select_related("user").prefetch_related("products").all()}
    return render(request,"shopapp/orders-list.html", context=context)


def create_order(request: HttpRequest) -> HttpResponse:
    """
    Фунция для создания нового заказа из заполненной на странице формы
    :param request: HttpRequest
    :return: HttpResponse
    """
    if request.method == "POST":
        # новый экземпляр формы при post запосе. Заполняется данными из запроса (заполненной формы)
        form = OrderForm(request.POST)
        if form.is_valid():
            form.save()
            url = reverse("shopapp:orders_list")
            return redirect(url)
    else:
        form = OrderForm()
        context = {
            "form": form,
        }
        return render(request, "shopapp/create-order.html", context=context)
