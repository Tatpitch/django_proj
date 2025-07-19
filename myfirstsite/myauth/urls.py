from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path


from .views import (
            set_cookie_view,
            get_cookie_view,
            set_session_view,
            get_session_view,
            logout_view,
            about_me_view,
            profile_update,
            UsersListView,
            UserProfileView,
            # UserUpdateView,
            MyLogoutView,
            AboutMeViews,
            RegisterViews
                    )

app_name = 'myauth'
urlpatterns = [
    # path("login/", login_view, name="login"),
    path("login/", LoginView.as_view(
        template_name="myauth/login.html",
        redirect_authenticated_user=True,),
         name="login"),
    path("logout/", MyLogoutView.as_view(), name="logout"),
    # path("logout/", logout_view, name="logout"),
    # path("about_me/", AboutMeViews.as_view(), name="about-me"),
    path("about_me/", about_me_view, name="about-me"),
    path("users/", UsersListView.as_view(), name="users_list"),
    path("users/<int:pk>/", UserProfileView.as_view(), name="user_profile"),
    path("users/<int:pk>/update/", profile_update, name="profile_update"),
    path("register/", RegisterViews.as_view(), name="register"),
    path("cookie/get", get_cookie_view, name="cookie-get"),
    path("cookie/set", set_cookie_view, name="qookie-set"),
    path("session/get", get_session_view, name="session-get"),
    path("session/set", set_session_view, name="session-set"),
    ]
