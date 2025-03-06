from django.urls import path
from .views import process_get_view, user_form, handel_file_upload

app_name = 'requestdataapp'
urlpatterns = [
    path("get/", process_get_view, name="process_get_view"),
    path("bio/", user_form, name="user_form"),
    path("upload/", handel_file_upload, name="handel_file_upload"),
]
