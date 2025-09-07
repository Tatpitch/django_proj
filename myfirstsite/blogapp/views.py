
from django.shortcuts import render
from django.views.generic import ListView, DetailView
from django.urls import reverse, reverse_lazy
from django.contrib.syndication.views import Feed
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


class LatestArticlesFeed(Feed):
    title = "Blog articles (latest)"    # заголовок RSS ленты
    description = "Update on changes"
    link = reverse_lazy("blogapp:articles_list")

    def items(self):
        """
        функция для получения информации о статьях для списка ленты
        :return:
        """
        return (
        Article.objects
        .filter(pub_date__isnull=False)
        .order_by('-pub_date')[:5]
        )

    def item_title(self, item: Article):
        return item.title

    def item_description(self, item: Article):
        return item.content[:200]

    def item_link(self, item: Article):
        return reverse("blogapp:article_detail", kwargs={"pk": item.pk})
