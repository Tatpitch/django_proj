from django.urls import path
from .views import (ArticlesListView,
                    ArticlesDetailView,
                    LatestArticlesFeed,
                    )

app_name = 'blogapp'

urlpatterns = [
    path("articles/", ArticlesListView.as_view(), name="articles_list"),
    path("articles/<int:pk>/", ArticlesDetailView.as_view(), name="article_detail"),
    path("articles/latest/feed/", LatestArticlesFeed(), name="articles_feed"),
    ]