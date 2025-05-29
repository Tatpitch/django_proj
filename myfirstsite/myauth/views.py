from django.contrib.auth.views import LogoutView
from django.shortcuts import render, redirect, reverse
from django.http import HttpResponse, HttpRequest
from django.contrib.auth import logout
from django.urls import reverse_lazy
from .models import Profile


def logout_view(request: HttpRequest):
    logout(request)
    return  redirect(reverse("myauth:login"))


class MyLogoutView(LogoutView):
    """
        Класс, наследующий от LogoutView, перенаправляющий пользователя
        после разлогинивани на страницу идентификации
        """
    next_page = reverse_lazy("myauth:login")


def set_cookie_view(request: HttpRequest) -> HttpResponse:
    """
    Функция для чтения данных из cookie пользователя
    :param request: HttpRequest
    :return: HttpResponse
    """
    response = HttpResponse("Cookie set")
    response.set_cookie("auto", "bus", max_age=3600)
    return response


def get_cookie_view(request: HttpRequest) -> HttpResponse:
    """
        Функция для установки данных в cookie пользователя
        :param request: HttpRequest
        :return: HttpResponse
        """
    value = request.COOKIES.get("auto", "default cookie")
    return HttpResponse(f"Cookie value: {value!r}")


def set_session_view(request: HttpRequest) -> HttpResponse:
    """
        Функция для чтения данных из session пользователя
        :param request: HttpRequest
        :return: HttpResponse
        """
    request.session["fog"] = "inhead"
    return HttpResponse("Sessiom set")

def get_session_view(request: HttpRequest) -> HttpResponse:
    """
        Функция для установки данных в session пользователя
        :param request: HttpRequest
         :return: HttpResponse
        """
    value = request.session.get("fog", "default session")
    return HttpResponse(f"Session value: {value!r}")

