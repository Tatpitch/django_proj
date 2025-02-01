from django.shortcuts import render
from django.http import HttpRequest
from timeit import default_timer
from .models import Product, Order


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


def list_products(request: HttpRequest):
    """
        функция для отображения запроса /products
        :param request: HttpRequest
        :return: HttpResponse
        """
    context = {"products": Product.objects.all()}
    return render(request,"shopapp/products-list.html", context=context)


def list_orders(request: HttpRequest):
    """
            функция для отображения запроса /orders
            :param request: HttpRequest
            :return: HttpResponse
            """
    context = {"orders": Order.objects.select_related("user").prefetch_related("products").all()}
    return render(request,"shopapp/orders-list.html", context=context)
