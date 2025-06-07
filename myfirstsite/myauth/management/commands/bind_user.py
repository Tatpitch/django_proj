from django.contrib.auth.models import User, Group, Permission
from django.core.management import BaseCommand
from django.views.defaults import permission_denied


class Command(BaseCommand):
    def handle(self, *args, **options):
        user = User.objects.get(pk=2)
        group, created = Group.objects.get_or_create(
            name="product_manager",
        )
        permission_profile = Permission.objects.get(
            codename="add_product",
        )
        permission_logentry = Permission.objects.get(
            codename="view_logentry",
        )
        # Добавление разрешения в группу
        group.permissions.add(permission_profile)
        # Добавление пользователя в группу
        user.groups.add(group)
        # Связать ользователя с разрешением
        user.user_permissions.add(permission_logentry)
        group.save()
        user.save()
