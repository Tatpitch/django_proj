from django.urls import path, include
from .views import home


app_name = 'mainapp'
urlpatterns = [
    path("", home, name="home"),
]
