from unittest.mock import patch
from django.test import SimpleTestCase
from django.urls import reverse


class CatalogTests(SimpleTestCase):
    def test_book(self):
        response = self.client.get(reverse('catalog:book_detail'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'catalog/book_detail.html')
        self.assertContains(response, 'Маленький принц')

    @patch('catalog.views.get_all_breeds', return_value=['african', 'chow', 'dingo'])
    @patch('catalog.views.get_dog_image', return_value='https://images.dog.ceo/test.jpg')
    def test_dogs(self, image, breeds):
        response = self.client.get(reverse('catalog:dogs'), {'breeds': 'african, chow, dingo'})
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'catalog/dogs.html')
        self.assertEqual(len(response.context['images']), 3)
        self.assertContains(response, '<ol', html=False)
        self.assertEqual(image.call_count, 3)

    @patch('catalog.views.get_all_breeds', return_value=['chow'])
    @patch('catalog.views.get_dog_image')
    def test_unknown_breed(self, image, breeds):
        response = self.client.get(reverse('catalog:dogs'), {'breeds': 'unknown'})
        self.assertContains(response, 'не найдена')
        image.assert_not_called()

    def test_book_price_and_static(self):
        response = self.client.get(reverse('catalog:book_detail'))
        self.assertContains(response, '550 ₽')
        self.assertContains(response, '/static/css/style.css')

    def test_book_list(self):
        response = self.client.get(reverse('catalog:book_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'base.html')
        self.assertTemplateUsed(response, 'catalog/book_list.html')
        self.assertTemplateUsed(response, 'includes/footer.html')
        self.assertEqual(len(response.context['books']), 3)
        self.assertContains(response, 'Мастер и Маргарита')
        self.assertContains(response, '790 ₽')
        self.assertContains(response, reverse('catalog:book_by_id', args=[2]))

    def test_book_by_id(self):
        response = self.client.get(reverse('catalog:book_by_id', args=[2]))
        self.assertContains(response, 'Мастер и Маргарита')
        self.assertContains(response, '790 ₽')

    def test_missing_book(self):
        response = self.client.get(reverse('catalog:book_by_id', args=[999]))
        self.assertEqual(response.status_code, 404)

    def test_currency_filter(self):
        from .templatetags.custom_filters import format_currency
        self.assertEqual(format_currency(550), '550 ₽')
