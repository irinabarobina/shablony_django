import requests
from django.shortcuts import render
from .dog_api import get_all_breeds, get_dog_image


def book_detail(request):
    """Задача № 3: передаём сведения о книге в HTML-шаблон."""
    book = {
        'title': 'Маленький принц',
        'author': 'Антуан де Сент-Экзюпери',
        'year': 1943,
        'genre': 'Сказка-притча',
        'description': 'История о маленьком путешественнике, дружбе и ответственности.',
        'available': True,
    }
    return render(request, 'catalog/book_detail.html', {'book': book})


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
