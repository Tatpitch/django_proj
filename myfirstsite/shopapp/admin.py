from csv import DictReader
from io import TextIOWrapper
from pyexpat.errors import messages

from django.contrib import admin
from django.db.models import QuerySet
from django.http import HttpRequest, HttpResponse
from django.urls import path
from django.shortcuts import render, redirect
from .forms import OrdersCSVImportForm
from .models import Product, Order
from django.contrib.auth import get_user_model
from .admin_mixins import ExportAsCSVMixin

User = get_user_model()

class OrderInline(admin.TabularInline):
    """
    Модель для вывода связанных заказов выбранного продукта
    (отображение связи «ко многим» на странице модели)
    """
    model = Product.orders.through


@admin.action(description="Archive product")
def mark_archived(modeladmin: admin.ModelAdmin, request: HttpRequest, queryset: QuerySet):
    """
    Пользовательское действие для установления archived=True для группы продуктов
    """
    queryset.update(archived=True)


@admin.action(description="Unarchive product")
def mark_unarchived(modeladmin: admin.ModelAdmin, request: HttpRequest, queryset: QuerySet):
    """
    Пользовательское действие для установления archived=False для группы продуктов
    """
    queryset.update(archived=False)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin, ExportAsCSVMixin):
    """
    класс для подключения к адм панели модели пользователя Product
    """
    actions = [
        mark_archived,
        mark_unarchived,
        "export_csv",
    ]
    inlines = [
        OrderInline,
    ]
    list_display = "pk", "name", "price", "discount", "description_short", "archived", "vegan_product"
    list_display_links = "pk", "name"
    ordering = "-price",
    search_fields = "name", "price", "description"
    fieldsets = [
        (None, {"fields": ("name", "description")}),
        ("Price options", {"fields": ("price", "discount"),
                        "classes": ("collapse", "wide"),}),
        ("Extra options", {"fields": ("archived", "vegan_product"),
                           "classes": ("collapse",),
                           "description": ("Extra options. Field archived for soft delete. Maek vegan products")}),
    ]

    def description_short(self, obj: Product) -> str:
        """
        функция для ограничения длины текста, выводимого в поле description
        :param obj: Product
        :return: усеченная строка
        """
        if len(obj.description) < 48:
            return obj.description
        return obj.description[:48] + "..."


class ProductInline(admin.TabularInline):
    """
        Модель для вывода связанных продуктов выбранного заказа
        (отображение связи «ко многим» на странице модели)
        """
    model = Order.products.through


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    # кастомный шаблон с кнопеой загрузки CSV файла
    change_list_template = "shopapp/orders_changelist.html"
    list_display = "delivery_address", "promocode", "create_at", "user_verbose"
    # для каждого заказа подгружаются связанные продукты
    inlines = [
        ProductInline,
    ]

    def get_queryset(self, request):
        """
        метод оптимизирующий подгрузки польователей и продуктов для заказов
        :param request:
        :return:
        """
        return Order.objects.select_related("user").prefetch_related("products")


    def user_verbose(self, obj: Order) -> str:
        """
        метод для вывода или first_name или username пользователя
        :param obj:
        :return:
        """
        return obj.user.first_name or obj.user.username

    def import_csv(self, request: HttpRequest) -> HttpResponse:
        """
        Функция для импорта в админке заказов из csv файла
        :param request: HttpRequest
        :return: HttpResponse
        """
        if request.method == "GET":
            form = OrdersCSVImportForm()
            context = {
                "form": form,
            }
            return render(
                request,
                "admin/csv_form.html",
                context
            )
        form = OrdersCSVImportForm(request.POST, request.FILES)
        if form.is_valid():
            csv_file = TextIOWrapper(
                form.files["csv_file"].file,
                encoding=request.encoding,
            )
            reader = DictReader(csv_file)
            created_orders = 0
            for row in reader:
                user_id = row.get('user_id')
                delivery_address = row.get('delivery_address')
                promocode = row.get('promocode')
                products_list = row.get('products_list','')
                try:
                    user=User.objects.get(pk=user_id)
                except User.DoesNotExist:
                    self.message_user(request,
                                      f"Пользователь с id {user_id} не найден",
                    )
                    continue
                order = Order.objects.create(
                    delivery_address=delivery_address,
                    promocode=promocode,
                    user=user,
                    )
                # имена продуктов - строка, где перечислены через запятую
                product_names = [p.strip() for p in products_list.split(',')]
                products = Product.objects.filter(name__in=product_names)
                order.products.set(products)
                created_orders += 1
            self.message_user(request, f"Data from CSX file upload - {created_orders} orders were imported")
            return redirect("..")   # возврвт на одну страницу выше

        context = {
            "form": form,
        }
        return render(
            request,
            "admin/csv_form.html",
            context,
            status=400
        )

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path(
                "import-orders-csv/",
                self.import_csv,
                name="import_csv",
                 )
        ]
        return custom_urls + urls



