from django.test import TestCase
from django.urls import reverse

from .models import Category, Product


class CategoryPageTests(TestCase):
	def setUp(self):
		self.categories = {
			"torta": Category.objects.create(category_name="Torta", category_slug="torta"),
			"embelsira": Category.objects.create(category_name="Embelsira", category_slug="embelsira"),
			"biskota": Category.objects.create(category_name="Biskota", category_slug="biskota"),
			"macaroons": Category.objects.create(category_name="Macaroons", category_slug="macaroons"),
			"panetone": Category.objects.create(category_name="Panetone", category_slug="panetone"),
			"akullore": Category.objects.create(category_name="Akullore", category_slug="akullore"),
		}
		for slug, category in self.categories.items():
			Product.objects.create(
				name=f"{slug} product",
				product_category=category,
			)

	def test_each_category_page_loads_its_products(self):
		pages = {
			"torta": "tortaPage",
			"embelsira": "embelsiraPage",
			"biskota": "biskotaPage",
			"macaroons": "macaroonsPage",
			"panetone": "panetonePage",
			"akullore": "akullorePage",
		}

		for slug, url_name in pages.items():
			with self.subTest(slug=slug):
				response = self.client.get(reverse(url_name))

				self.assertEqual(response.status_code, 200)
				self.assertContains(response, f"{slug} product")
				self.assertEqual(response.context["detail_cat"], self.categories[slug])

	def test_generic_category_page_loads_any_category(self):
		response = self.client.get(reverse("categoryPage", args=["torta"]))

		self.assertEqual(response.status_code, 200)
		self.assertContains(response, "torta product")
