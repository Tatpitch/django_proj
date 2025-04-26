from django.shortcuts import render, redirect, reverse
from django.http import HttpRequest, HttpResponse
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
    template_name = "shopapp/products-list.html"
    queryset = Product.objects.filter(archived=False)
    context_object_name = "products"


def list_products(request: HttpRequest) -> HttpResponse:
    """
        функция для отображения запроса /products
        :param request: HttpRequest
        :return: HttpResponse
        """
    context = {"products": Product.objects.all()}
    return render(request,"shopapp/products-list.html", context=context)


def create_product(request: HttpRequest) -> HttpResponse:
    """
    Фунция для создания нового продукта из заполненной на странице формы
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
