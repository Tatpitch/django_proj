from django.shortcuts import render
from django.views.generic import ListView, DetailView
from .models import Article

class ArticlesListView(ListView):
    """
    Класс для вывода списка списка статей из БД
    """
    model = Article
    template_name = "blogapp/articles-list.html"
    queryset = (
        Article.objects
        .select_related('author', 'category')
        .prefetch_related('tags')
        .defer('content')
        .order_by('-pub_date')
        .filter(pub_date__isnull=False)
    )
    context_object_name = "articles"


class ArticlesDetailView(DetailView):
    """
    Класс для вывода детальной информации о статье из БД
    """
    model = Article
    template_name = "blogapp/article-detail.html"