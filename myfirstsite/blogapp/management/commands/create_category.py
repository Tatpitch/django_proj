from django.core.management import BaseCommand
from blogapp.models import Category

class Command(BaseCommand):
    """
        Create category
        """
    def handle(self, *args, **options):
        self.stdout.write("Create categories")
        category_names = [
            "news",
            "sport",
            "music",
              ]
        categories = [
            Category(name=name)
            for name in category_names
            ]
        result = Category.objects.bulk_create(categories)
        for obj in result:
            print(obj)
            self.stdout.write(self.style.SUCCESS("Authors create successfully"))