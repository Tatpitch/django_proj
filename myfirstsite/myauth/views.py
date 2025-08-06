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

from .models import Profile
from .forms import AvatarForm, UserUpdateForm, UserProfileUpdateForm


class AboutMeViews(UpdateView):
    """
    Класс для просмотра информации о пользователе и смены аватара
    """
    model = Profile
    fields = ("avatar", )
    success_url = reverse_lazy("myauth:about-me")
    template_name = "myauth/about-me.html"
    def get_object(self, queryset=None):
        return self.request.user.profile


class UsersListView(ListView):
    """
    Класс для вывода списка всех пользователей из БД
    """

    template_name = "myauth/users-list.html"
    queryset = User.objects.all()
    context_object_name = "users"


class UserProfileView(DetailView):
    """
    Класс для отображения страницы профиля выбранного в списке пользователя
    """
    template_name = "myauth/user-profile.html"
    model = User
    context_object_name = "user"


class ProfileUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    """
    Класс для отображения страницы редактирования профиля выбранного в списке пользователя
    """
    model = Profile
    template_name = "myauth/profile-update.html"
    form_class = UserProfileUpdateForm
    def get_object(self, queryset=None):
        # получить профиль  пользователя - владельца профиля (по pk)
        return get_object_or_404(Profile, user_id=self.kwargs['pk'])

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.get_object().user

        if self.request.POST:
            context['user_form'] = UserUpdateForm(self.request.POST, instance=user)
            context['profile_form'] = UserProfileUpdateForm(self.request.POST, instance=self.get_object())
        else:
            context['user_form'] = UserUpdateForm(instance=user)
            context['profile_form'] = UserProfileUpdateForm(instance=self.get_object())
        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        user_form = UserUpdateForm(request.POST, instance=self.object.user)
        user_profile_form = UserProfileUpdateForm(request.POST, request.FILES, instance=self.object)
        if user_form.is_valid() and user_profile_form.is_valid():
            user_form.save()
            user_profile_form.save()
            return self.form_valid(user_profile_form)
        else:
            return self.form_invalid(user_profile_form)

    def get_success_url(self):
        return reverse_lazy('myauth:user_profile', kwargs={'pk': self.object.user.pk})

    def test_func(self):
        profile_user = self.get_object().user
       # Доступ только для владельца профиля или staff пользователей
        return self.request.user.is_staff or (self.request.user == profile_user)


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

