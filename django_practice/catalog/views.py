import requests
from django.http import Http404
from django.shortcuts import render
from .dog_api import get_all_breeds, get_dog_image


# Учебные данные: передаются в шаблоны через context.
BOOKS = [
    {
        'id': 1,
        'title': 'Маленький принц',
        'author': 'Антуан де Сент-Экзюпери',
        'year': 1943,
        'genre': 'Сказка-притча',
        'description': 'История о маленьком путешественнике, дружбе и ответственности.',
        'available': True,
        'price': 550,
    },
    {
        'id': 2,
        'title': 'Мастер и Маргарита',
        'author': 'Михаил Булгаков',
        'year': 1967,
        'genre': 'Роман',
        'description': 'Роман о любви, творчестве и выборе между добром и злом.',
        'available': True,
        'price': 790,
    },
    {
        'id': 3,
        'title': 'Вокруг света за 80 дней',
        'author': 'Жюль Верн',
        'year': 1873,
        'genre': 'Приключенческий роман',
        'description': 'История необычного путешествия вокруг света.',
        'available': False,
        'price': 620,
    },
]


def book_detail(request, book_id=1):
    """Задачи № 3 и 4: сведения о книге, включая цену."""
    book = next((item for item in BOOKS if item['id'] == book_id), None)
    if book is None:
        raise Http404('Книга не найдена')
    return render(request, 'catalog/book_detail.html', {'book': book})


def book_list(request):
    """Задача № 5: передаём список книг в дочерний шаблон."""
    return render(request, 'catalog/book_list.html', {'books': BOOKS})


def dogs(request):
    """Показываем список пород и фотографии выбранных собак."""
    query = request.GET.get('breeds', '').strip()
    breeds, images, errors = [], [], []
    try:
        breeds = get_all_breeds()
    except (requests.RequestException, ValueError, KeyError):
        errors.append('Dog API недоступен. Попробуйте обновить страницу позже.')

    selected = list(dict.fromkeys(part.strip().lower() for part in query.split(',')
                                  if part.strip()))
    if query and not selected:
        errors.append('Введите хотя бы одну породу.')
    if len(selected) > 10:
        errors.append('За один запрос можно выбрать не более 10 пород.')
        selected = selected[:10]
    for breed in selected:
        if not breeds:
            break
        if breed not in breeds:
            errors.append(f'Порода «{breed}» не найдена в списке.')
            continue
        try:
            images.append({'breed': breed, 'url': get_dog_image(breed)})
        except (requests.RequestException, ValueError, KeyError):
            errors.append(f'Не удалось получить фото породы «{breed}».')
    return render(request, 'catalog/dogs.html', {
        'breeds': breeds, 'images': images, 'errors': errors, 'query': query,
    })
