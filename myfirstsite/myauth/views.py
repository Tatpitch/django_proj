from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import LogoutView
from django.shortcuts import render, redirect, reverse
from django.http import HttpResponse, HttpRequest
from django.contrib.auth import logout, authenticate, login
from django.urls import reverse_lazy
from django.views.generic import TemplateView, CreateView
from .models import Profile


class AboutMeViews(TemplateView):
    """
    Класс для просмотра информации о пользователе
    """
    template_name = "myauth/about-me.html"


class RegisterViews(CreateView):
    form_class = UserCreationForm
    template_name = "myauth/register.html"
    success_url = reverse_lazy("myauth:about-me")
    def form_valid(self, form):
        response = super().form_valid(form)
        Profile.objects.create(user=self.object)
        username = form.cleaned_data.get("username")
        password = form.cleaned_data.get("password1")
        user = authenticate(
            self.request,
            username=username,
            password=password
        )
        login(request=self.request, user=user)

        return response




def logout_view(request: HttpRequest):
    logout(request)
    return  redirect(reverse("myauth:login"))

# def logout_1(request):
#     if request.method == 'POST':
#         messages.success(
#             request, "Awesome! You have been logged out successfully!")
#         return LogoutView.as_view(next_page='myauth:login')(request)
#     else:
#         return render(request, 'myauth/logout.html')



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

