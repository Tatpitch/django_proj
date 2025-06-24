from django.test import TestCase
from django.urls import reverse
# from setuptools.package_index import user_agent


class GetCookieViewTestCase(TestCase):
    def test_get_cookie_view(self):
        url = reverse("myauth:cookie-get")
        print(url)
        # user_agent = request.
        response = self.client.get(url, HTTP_USER_AGENT='Mosilla/5.0')
        self.assertContains(response, "Cookie value")
