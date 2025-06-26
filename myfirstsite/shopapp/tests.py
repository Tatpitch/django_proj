from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User, Permission
from .models import Product



class ProductCreateViewTestCase(TestCase):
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
        User.objects.filter(username="testuser").delete()
        super().tearDownClass()

    def setUp(self):
        # Авторизация пользователя
        self.client.login(username="testuser",
            password="testpass")


    def tearDown(self):
        # self.product.delete()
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
                                    HTTP_USER_AGENT='Mosilla/5.0'
                                    )
        # проверка перенаправления
        self.assertRedirects(response,reverse("shopapp:products_list"))


class ProductDetailViewTestCase(TestCase):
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
        User.objects.filter(username="testuser").delete()
        super().tearDownClass()

    def setUp(self):
        # Авторизация пользователя
        self.client.login(username="testuser",
                          password="testpass")
        # Создание тестового продукта
        self.product = Product.objects.create(
            name="table",
            price="123.45",
            description="A good table",
            discount="10",
            create_by=self.user
        )

    def tearDown(self):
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

