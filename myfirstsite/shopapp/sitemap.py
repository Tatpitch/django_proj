from django.contrib.sitemaps import Sitemap
from .models import Product

class ShopSitemap(Sitemap):
    """
         функция для получения информации о продуктах для карты сайта
        :return:
        """
    changefreq = "daily"
    priority = 0.8

    def items(self):
        return (
            Product.objects
            .filter(archived=False)
            .order_by('-create_at')[:5]
        )

    def lastmod(self, obj: Product):
        return obj.create_at
