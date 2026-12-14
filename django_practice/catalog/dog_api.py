"""Практика № 2: запросы к Dog API."""
import requests

BASE_URL = 'https://dog.ceo/api'


def get_all_breeds():
    """Возвращает список пород и подпород для нумерованного вывода."""
    response = requests.get(f'{BASE_URL}/breeds/list/all', timeout=10)
    response.raise_for_status()
    data = response.json()
    if data['status'] != 'success':
        raise ValueError('Не удалось получить список пород.')
    breeds = []
    for breed, subbreeds in sorted(data['message'].items()):
        breeds.append(breed)
        for subbreed in sorted(subbreeds):
            breeds.append(f'{breed}/{subbreed}')
    return breeds


def get_dog_image(breed):
    """Получает URL случайной фотографии указанной породы."""
    response = requests.get(f'{BASE_URL}/breed/{breed}/images/random', timeout=10)
    response.raise_for_status()
    data = response.json()
    if data['status'] != 'success':
        raise ValueError('Не удалось получить фотографию.')
    return data['message']
