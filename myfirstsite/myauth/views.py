from pyexpat.errors import messages

from django.contrib.auth.forms import UserCreationForm
from django.views import View
from django.shortcuts import render, redirect, reverse, get_object_or_404
from django.http import HttpResponse, HttpRequest
from django.contrib.auth import logout, authenticate, login
from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy
from django.views.generic import TemplateView, CreateView, ListView, DetailView, UpdateView
from django.contrib.auth.mixins import UserPassesTestMixin, LoginRequiredMixin
from django.contrib.auth.models import User
from django.db import transaction
from django.contrib import messages

# from Forms.mysite.requestdataapp.views import user_form
from .models import Profile
from .forms import AvatarForm, UserUpdateForm, UserProfileUpdateForm


class AboutMeViews(TemplateView):
    """
    Класс для просмотра информации о пользователе
    """
    template_name = "myauth/about-me.html"


@login_required
def about_me_view(request: HttpRequest):
    profile = request.user.profile
    if request.method == "POST":
        form = AvatarForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect("/accounts/about_me/")
    else:
        form = AvatarForm(instance=profile)
    return render(request, "myauth/about-me.html", {
        "profile": profile,
        "form": form,
    })

class UsersListView(ListView):
    """
    Класс для вывода списка всех пользователей из БД
    """

    template_name = "myauth/users-list.html"
    queryset = User.objects.all()
    context_object_name = "users"


class UserProfileView(DetailView):
    """
    Класс для отображения страницы профиля выбранного пользователе
    """
    template_name = "myauth/user-profile.html"
    model = User
    context_object_name = "user"


@login_required
# @transaction.atomic()
def profile_update(request: HttpRequest, pk: int):
    user = get_object_or_404(User, pk=pk)
    if request.user!= user:
        return redirect('myauth:profile_update', pk=pk)
    profile = user.profile
    if request.method == "POST":
        user_form = UserUpdateForm(request.POST, instance=user)
        user_profile_form = UserProfileUpdateForm(request.POST, request.FILES, instance=profile)
        if user_form.is_valid() and user_profile_form.is_valid():
            user_form.save()
            user_profile_form.save()
            # messages.success(request, "Profile update!")
            return redirect(
                'myauth:user_profile', pk=pk)
        # else:
        #     messages.error(request, "Correct data in form")
    else:
        user_form = UserUpdateForm(instance=user)
        user_profile_form = UserProfileUpdateForm(instance=profile)
    return render(request, "myauth/profile-update.html", {
        "user_form": user_form,
        "profile_form": user_profile_form,
        })
    # def get_success_url(self):
    #     return reverse(
    #         "myauth:user_profile",
    #         kwargs={"pk": self.object.pk}
    #     )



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


class MyLogoutView(View):
    """
        Класс, наследующий от View, перенаправляющий пользователя
        после разлогинивания на страницу идентификации
        """
    def get(self, request: HttpRequest):
        return render(request, "myauth/logout.html")

    def post(self, request: HttpRequest):
        logout(request)
        return redirect('/accounts/login/')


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

