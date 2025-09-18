import logging
from django.shortcuts import render, redirect, reverse, get_object_or_404
from django.http import (HttpRequest,
                         HttpResponse,
                         HttpResponseRedirect,
                         JsonResponse,
                         Http404,)
from django.urls import reverse_lazy
from django.utils.decorators import method_decorator
from django.contrib.syndication.views import Feed
from django.views import View
from django.core.cache import cache
from django.core.serializers import serialize
from django.views.generic import (
    TemplateView,
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
    )
from django.contrib.auth.mixins import PermissionRequiredMixin, UserPassesTestMixin
from django.contrib.auth.decorators import user_passes_test, login_required
from timeit import default_timer
from django.contrib.auth import get_user_model
from .models import Product, Order
from .forms import ProductForm, OrderForm

log = logging.getLogger(__name__)
User = get_user_model()

def shop_index(request: HttpRequest):
    """
    функция для отображения запроса /shop
    :param request: HttpRequest
    :return: HttpResponse
    """
    products = [
        {'name': 'milk', 'price': 200},
        {'name': 'bread', 'price': 100},
        {'name': 'eggs', 'price': 150},
        {'name': 'butter','price': 300},
        {'name': 'cheese', 'price': 1000},
    ]
    context = {"time_running": default_timer(), "products": products}
    log.debug("Products for shop index %s", products)
    log.info("Rendering shop index")
    return render(request, "shopapp/shop-index.html", context=context)


class ProductsListView(ListView):
    """
    Класс для вывода списка всех неархивированных продуктов из БД
    """
    template_name = "shopapp/products-list.html"
    queryset = Product.objects.filter(archived=False)
    context_object_name = "products"


class ProductDetailView(DetailView):
    """
    Класс для отображения детальной информации о выбранном продукте
    """
    template_name = "shopapp/product-details.html"
    model = Product
    context_object_name = "product"


class ProductCreateView(PermissionRequiredMixin, CreateView):
    """
    Класс для создания нового продукта
    """
    permission_required = "shopapp.add_product"
    model = Product
    # поля, которые заполнят пользователь
    fields = "name", "price", "description", "discount"
    success_url = reverse_lazy("shopapp:products_list")
    def form_valid(self, form):
        form.instance.create_by = self.request.user   # связать создаваемый продукт с текущим пользователем
        return super().form_valid(form)


class ProductUpdateView(UserPassesTestMixin, UpdateView):
    """
    Класс для изменения выбранного продукта
    """
    model = Product
    fields = "name", "price", "description", "discount"
    template_name_suffix = "_update_form"
    def test_func(self):
        obj = self.get_object()
        user = self.request.user
        if user.is_superuser:
            return True
        return user.has_perm("shopapp.change_product") and obj.create_by == user

    def get_success_url(self):
        return reverse(
            "shopapp:product_details",
            kwargs={"pk": self.object.pk}
        )


class ProductDeleteView(DeleteView):
    """
    Класс дла архивирования продукта
    """
    model = Product
    success_url = reverse_lazy("shopapp:products_list")
    def form_valid(self, form):
        success_url = self.get_success_url()
        self.object.archived = True
        self.object.save()
        return HttpResponseRedirect(success_url)

class LatestProductsFeed(Feed):
    title = "Latest Products"
    link = "/products/latest/feed/"
    description = "Updates on the latest products in the shop."

    def items(self):
        return Product.objects.order_by('-create_at')[:5]

    def item_title(self, item):
        return item.name

    def item_description(self, item):
        return item.description

    def item_link(self, item):
        return item.get_absolute_url()

class OrdersListView(ListView):
    """
    Класс для отображения списка заказов
    """
    queryset = (
        Order.objects
        .select_related("user")
        .prefetch_related("products")
    )


class OrderDetailView(DetailView):
    """
    Класс для отображения деталей выбранного заказа
    """
    queryset = (
        Order.objects
        .select_related("user")
        .prefetch_related("products")
    )


class OrderUpdateView(UpdateView):
    """
    Класс для изменения выбранного заказа
    """
    # model = Order
    queryset = (
        Order.objects
        .select_related("user")
        .prefetch_related("products")
    )
    fields = "delivery_address", "promocode", "user", "products"
    template_name_suffix = "_update_form"
    def get_success_url(self):
        return reverse(
            "shopapp:order_details",
            kwargs={"pk": self.object.pk}
        )


class OrderCreateView(CreateView):
    """
     Класс для создания нового заказа из заполненной на странице формы
    """
    model = Order
    fields = "delivery_address", "promocode", "user", "products"
    success_url = reverse_lazy("shopapp:orders_list")


class OrderDeleteView(DeleteView):
    """
    Класс дла удаления выбранного заказа
    """
    model = Order
    success_url = reverse_lazy("shopapp:orders_list")


@method_decorator(login_required, name='dispatch')
class UserOrdersListView(ListView):
    model = Order
    template_name = "shopapp/user_orders_list.html"
    context_object_name = "orders"

    def get_queryset(self):
        user_id = self.kwargs.get('user_id')
        # Получаем пользователя или ошибку 404
        self.owner = get_object_or_404(User, pk=user_id)
        # Фильтр по пользователю для заказов
        return Order.objects.filter(user=self.owner)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # добавить пользователя
        context['owner'] = self.owner
        return context

class UserOrdersExportView(View):
    """
    Класс для экспорта информации о заказах выбранного пользователя
    """
    def get(self, request, user_id):
        # пробуем получить пользователя из кеша по ключу
        user = cache.get(f'user_{user_id}')
        if not user:
            # Если нет в кеше, то получить из БД
            try:
                user = User.objects.get(pk=user_id)
                cache.set(f'user_{user_id}', user, 300)     # кешируем на 5 мин
            except User.DoesNotExist:
                raise Http404(f"Пользователь с id {user_id} не найден")
        # Получение из кеша сериализованных заказов по ключу
        cache_key = f'user_orders_{user_id}'
        data = cache.get(cache_key)
        if not data:
            # Если нет в кеше, то получить из БД
            orders = Order.objects.filter(user=user).order_by('pk')
            data = serialize('json', orders)
            cache.set(cache_key, data, 300)       # кешируем на 5 мин
        return JsonResponse(data, safe=False, json_dumps_params={'indent': 2, 'sort_keys': True})


@user_passes_test(lambda us: us.is_staff)
def export_info_orders_to_json(request: HttpRequest) -> JsonResponse:
    orders = Order.objects.prefetch_related('products').all()
    orders_data = []
    for order in orders:
        orders_data.append(
            {
                "pk": order.pk,
                "delivery_address": order.delivery_address,
                "promocode": order.promocode or "",
                "user": order.user.pk,
                "products": list(order.products.values_list("pk", flat=True))
            }
        )
    return JsonResponse({"orders": orders_data}, status=200)

