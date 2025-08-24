from unicodedata import category

from django.core.management import BaseCommand
from blogapp.models import Category, Author, Tag, Article


class Command(BaseCommand):
    """
        Create article
        """
    def handle(self, *args, **options):
        self.stdout.write("Create article")
        author1 = Author.objects.get(id=1)
        author2 = Author.objects.get(id=2)
        author3 = Author.objects.get(id=3)
        category1 = Category.objects.get(id=1)
        category2 = Category.objects.get(id=2)
        category3 = Category.objects.get(id=3)
        art1, created = Article.objects.get_or_create(
            title="Article 1",
            content="Content1",
            pub_date="2024-03-03",
            author=author1,
            category=category1,
            )
        art2, created = Article.objects.get_or_create(
            title="Article 2",
            content="Content2",
            pub_date="2024-04-04",
            author=author2,
            category=category2,
        )
        art3, created = Article.objects.get_or_create(
            title="Article 3",
            content="Content3",
            pub_date="2024-05-05",
            author=author3,
            category=category3,
        )
        articles = [
            art1.title,
            art2.title,
            art3.title,
        ]
        for art in articles:
            print(art)
        tags1 = Tag.objects.filter(id__in=[1, 2, 3])
        tags2 = Tag.objects.filter(id__in=[2, 3, 4])
        tags3 = Tag.objects.filter(id__in=[3, 4, 5])
        art1.tags.add(*tags1)
        art2.tags.add(*tags2)
        art3.tags.add(*tags3)
        self.stdout.write(self.style.SUCCESS("Articles create successfully"))
