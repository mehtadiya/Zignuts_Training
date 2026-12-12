from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Product


class ProductModelTest(TestCase):
    def test_str_returns_name(self):
        product = Product.objects.create(
            name="Mouse", description="Wireless mouse",
            price="599.00", stock_quantity=20, category="Electronics"
        )
        self.assertEqual(str(product), "Mouse")


class ProductAPITest(APITestCase):
    def setUp(self):
        self.product = Product.objects.create(
            name="Mouse", description="Wireless mouse",
            price="599.00", stock_quantity=20, category="Electronics"
        )
        self.data = {
            "name": "Keyboard",
            "description": "Mechanical keyboard",
            "price": "1499.00",
            "stock_quantity": 10,
            "category": "Electronics",
        }
        self.list_url = reverse("product-list")
        self.detail_url = reverse("product-detail", args=[self.product.id])

    def test_create_product(self):
        response = self.client.post(self.list_url, self.data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Product.objects.count(), 2)

    def test_list_products(self):
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_retrieve_product(self):
        response = self.client.get(self.detail_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], "Mouse")

    def test_update_product(self):
        response = self.client.put(self.detail_url, self.data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.product.refresh_from_db()
        self.assertEqual(self.product.name, "Keyboard")

    def test_delete_product(self):
        response = self.client.delete(self.detail_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Product.objects.count(), 0)

    def test_negative_price(self):
        self.data["price"] = "-100"
        response = self.client.post(self.list_url, self.data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("price", response.data)
        self.assertEqual(Product.objects.count(), 1)

    def test_zero_price(self):
        self.data["price"] = "0"
        response = self.client.post(self.list_url, self.data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("price", response.data)
        self.assertEqual(Product.objects.count(), 1)

    def test_negative_stock(self):
        self.data["stock_quantity"] = -5
        response = self.client.post(self.list_url, self.data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("stock_quantity", response.data)
        self.assertEqual(Product.objects.count(), 1)