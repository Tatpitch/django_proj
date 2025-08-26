from django.core.management import BaseCommand
from blogapp.models import Tag

class Command(BaseCommand):
    """
        Create tags
        """
    def handle(self, *args, **options):
        self.stdout.write("Create categories")
        tag_names = [
            "job",
            "culture",
            "interview",
            "weather",
            "traditions",
              ]
        tags = [
            Tag(name=name)
            for name in tag_names
            ]
        result = Tag.objects.bulk_create(tags)
        for obj in result:
            print(obj)
            self.stdout.write(self.style.SUCCESS("Tags create successfully"))