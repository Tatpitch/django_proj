from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User, Permission
from .models import Product, Order


class ProductCreateViewTestCase(TestCase):
    """
    Класс теста на создание нового продукта
    """
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # создание тестового пользователя с разрешением
        cls.user = User.objects.create_user(
            username="testuser",
            password="testpass"
        )
        permission = Permission.objects.get(codename="add_product")
        cls.user.user_permissions.add(permission)

    @classmethod
    def tearDownClass(cls):
        # удаление тестового пользователя
         cls.user.delete()
         super().tearDownClass()

    def setUp(self):
        # Авторизация тестового пользователя
        self.client.force_login(self.user)


    def tearDown(self):
        self.client.logout()


    def test__create_product(self):
        url = reverse("shopapp:product_create")
        response = self.client.post(url,
                                    {
                                        "name": "table",
                                        "price": "123.45",
                                        "description": "A good table",
                                        "discount": "10",
                                        "create_by": self.user,
                                    },
                                    # HTTP_USER_AGENT='Mosilla/5.0'
                                    )
        # проверка перенаправления
        self.assertRedirects(response,reverse("shopapp:products_list"))


class ProductDetailViewTestCase(TestCase):
    """
        Класс теста на вывод деталей тестового продукта
    """
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # создание пользователя с разрешением
        cls.user = User.objects.create_user(
            username="testuser",
            password="testpass"
        )
        permission = Permission.objects.get(codename="add_product")
        cls.user.user_permissions.add(permission)

    @classmethod
    def tearDownClass(cls):
        # удаление тестового пользователя
        cls.user.delete()
        super().tearDownClass()

    def setUp(self):
        # Авторизация тестового пользователя
        self.client.force_login(self.user)
        # Создание тестового продукта
        self.product = Product.objects.create(
            name="table",
            price="123.45",
            description="A good table",
            discount="10",
            create_by=self.user
        )

    def tearDown(self):
        # удаление тестового продукта и logout
        self.product.delete()
        self.client.logout()


    def test_get_product(self):
        url = reverse("shopapp:product_details", kwargs={'pk':self.product.pk})
        response = self.client.get(url, HTTP_USER_AGENT='Mosilla/5.0')
        self.assertEqual(response.status_code, 200)


    def test_get_product_and_check_content(self):
        url = reverse("shopapp:product_details", kwargs={'pk':self.product.pk})
        response = self.client.get(url, HTTP_USER_AGENT='Mosilla/5.0')
        # проверка содержимого ответа
        self.assertContains(response, self.product.name)
        self.assertContains(response, self.product.discount)


class OrderDetailViewTestCase(TestCase):
    """
         Класс теста на вывод деталей тестового заказа
    """
    @classmethod
    def setUpClass(cls) -> None:
        """
        создание тестового пользователя с разрешением
        """
        super().setUpClass()
        cls.user = User.objects.create_user(
            username="testuser",
            password="testpass"
        )
        permission = Permission.objects.get(codename="view_order")
        cls.user.user_permissions.add(permission)

    @classmethod
    def tearDownClass(cls) -> None:
        """
        удаление тестового пользовател
        :return:
        """
        cls.user.delete()
        super().tearDownClass()


    def setUp(self) -> None:
        """
        Авторизация тестового пользователя и оздание тестового заказа
        :return:
        """
        self.client.force_login(self.user)
        self.order = Order.objects.create(
            delivery_address="Test address 555",
            promocode="Testcode22",
            user=self.user
            )


    def tearDown(self) -> None:
        """
        # удаление тестового заказа и logout
        :return:
        """
        self.order.delete()
        self.client.logout()


    def test_order_details(self):
        url = reverse("shopapp:order_details", kwargs={'pk':self.order.pk})
        response = self.client.get(url, HTTP_USER_AGENT='Mosilla/5.0')
        # проверка статуса ответа
        self.assertEqual(response.status_code, 200)

        # проверка содержимого ответа
        self.assertContains(response, self.order.delivery_address)
        self.assertContains(response, self.order.promocode)
        # проверка контекста
        context_order = response.context['order']
        self.assertEqual(context_order.pk, self.order.pk)


class OrdersExportTestCase(TestCase):
    """
    Класс для тестирования выгрузки информации по заказам
    """
    fixtures = ['shopapp/fixtures/users_fixture.json',
                'shopapp/fixtures/orders_fixture.json',
                'shopapp/fixtures/products_fixture.json',]

    @classmethod
    def setUpClass(cls) -> None:
        super().setUpClass()
        """
            создание тестового пользователя с уровнем доступа
        """
        cls.user = User.objects.create_user(
            username="testuser",
            password="testpass",
            is_staff=True)


    @ classmethod
    def tearDownClass(cls) -> None:
        """
            удаление тестового пользовател
            :return:
        """
        cls.user.delete()
        super().tearDownClass()


    def setUp(self) -> None:
        """
            Авторизация тестового пользователя
            :return:
        """
        self.client.force_login(self.user)


    def test_export_orders(self):
        url = reverse("shopapp:orders_get")
        response = self.client.get(url, HTTP_USER_AGENT='Mosilla/5.0')
        data = response.json()
        # проверка статуса ответа
        self.assertEqual(response.status_code, 200)
        # проверка структуры ответа
        self.assertIn("orders", data)
        # проверка содержимого ответа
        orders = Order.objects.all()
        orders_ = data["orders"]
        for o, o_ in zip(orders, orders_):
            self.assertEqual(o.pk, o_.pk)


