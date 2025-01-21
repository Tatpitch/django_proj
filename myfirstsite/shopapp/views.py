from django.shortcuts import render
from django.http import HttpRequest
from timeit import default_timer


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
