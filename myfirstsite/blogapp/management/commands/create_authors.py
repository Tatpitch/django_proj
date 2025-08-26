from django.core.management import BaseCommand
from blogapp.models import Author

class Command(BaseCommand):
    """
        Create author
        """

    def handle(self, *args, **options):
        self.stdout.write("Create authors")
        author_names = [
            "Nick P",
            "Mikle H",
            "Tim R",
              ]
        authors = [
            Author(name=name)
            for name in author_names
            ]
        result = Author.objects.bulk_create(authors)
        for obj in result:
            print(obj)
        # for product_name in products_names:
        #     product, created = Product.objects.get_or_create(name=product_name)
        #     self.stdout.write(f"Create product {product.name}")
        self.stdout.write(self.style.SUCCESS("Authors create successfully"))