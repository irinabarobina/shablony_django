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
