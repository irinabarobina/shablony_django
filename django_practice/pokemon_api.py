"""Практика № 1: список первых 20 покемонов и сведения о выбранном."""
import re
import requests

BASE_URL = 'https://pokeapi.co/api/v2/pokemon/'


def get_pokemon_list():
    response = requests.get(BASE_URL, params={'limit': 20, 'offset': 0}, timeout=10)
    response.raise_for_status()
    return [item['name'] for item in response.json()['results']]


def get_pokemon(name):
    name = name.strip().lower()
    if not re.fullmatch(r'[a-z0-9-]+', name):
        raise ValueError('Введите имя покемона латинскими буквами.')
    response = requests.get(f'{BASE_URL}{name}/', timeout=10)
    if response.status_code == 404:
        raise ValueError(f'Покемон «{name}» не найден.')
    response.raise_for_status()
    data = response.json()
    return {
        'name': data['name'],
        'types': [item['type']['name'] for item in data['types']],
        'weight': data['weight'] / 10,  # гектограммы -> килограммы
        'height': data['height'] / 10,  # дециметры -> метры
        'abilities': [item['ability']['name'] for item in data['abilities']],
        'stats': {item['stat']['name']: item['base_stat'] for item in data['stats']},
    }


def print_pokemon(pokemon, show_stats=False):
    print(f"Имя: {pokemon['name']}")
    print(f"Тип: {', '.join(pokemon['types'])}")
    print(f"Вес: {pokemon['weight']:g} кг")
    print(f"Рост: {pokemon['height']:g} м")
    print(f"Способности: {', '.join(pokemon['abilities'])}")
    if show_stats:
        for name, value in pokemon['stats'].items():
            print(f'{name}: {value}')


def main():
    try:
        print('Первые 20 покемонов:')
        for number, name in enumerate(get_pokemon_list(), 1):
            print(f'{number}. {name}')
        name = input('\nИмя покемона: ')
        print_pokemon(get_pokemon(name))
    except (requests.RequestException, ValueError, KeyError) as error:
        print(f'Ошибка: {error}')


if __name__ == '__main__':
    main()
