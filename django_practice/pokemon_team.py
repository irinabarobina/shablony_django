"""Практика № 3: менеджер команды и тренировочный бой."""
import requests
from pokemon_api import get_pokemon, print_pokemon


class PokemonTeam:
    def __init__(self):
        self.members = {}

    def add(self, name):
        name = name.strip().lower()
        if name in self.members:
            raise ValueError('Такой покемон уже есть в команде.')
        pokemon = get_pokemon(name)
        # API также принимает числовой ID: проверяем каноническое имя.
        if pokemon['name'] in self.members:
            raise ValueError('Такой покемон уже есть в команде.')
        self.members[pokemon['name']] = pokemon
        return pokemon

    def remove(self, name):
        pokemon = self.find(name)
        del self.members[pokemon['name']]

    def find(self, name):
        name = name.strip().lower()
        if name not in self.members:
            raise ValueError('Покемон не найден в команде.')
        return self.members[name]

    def show(self):
        if not self.members:
            print('Команда пока пуста.')
        for pokemon in self.members.values():
            print_pokemon(pokemon, show_stats=True)
            print('-' * 30)

    def battle(self, first, second):
        """Учебный бой: HP, атака, защита и скорость берутся из API."""
        a, b = self.find(first), self.find(second)
        if a['name'] == b['name']:
            raise ValueError('Выберите двух разных покемонов.')
        fighters = [a, b]
        fighters.sort(key=lambda p: p['stats']['speed'], reverse=True)
        hp = {p['name']: p['stats']['hp'] for p in fighters}
        log = []
        while all(value > 0 for value in hp.values()):
            for attacker, defender in [fighters, fighters[::-1]]:
                damage = max(1, attacker['stats']['attack'] - defender['stats']['defense'] // 2)
                name = defender['name']
                hp[name] = max(0, hp[name] - damage)
                log.append(f"{attacker['name']} наносит {damage} урона; {name}: HP {hp[name]}")
                if hp[name] == 0:
                    return attacker['name'], log


def main():
    team = PokemonTeam()
    while True:
        print('\n1. Добавить покемона\n2. Удалить покемона\n3. Показать команду'
              '\n4. Найти по имени\n5. Тренировочный бой\n0. Выход')
        choice = input('Выберите действие: ').strip()
        try:
            if choice == '0':
                break
            if choice == '1':
                pokemon = team.add(input('Имя покемона: '))
                print(f"{pokemon['name']} добавлен в команду.")
            elif choice == '2':
                team.remove(input('Имя покемона: '))
                print('Покемон удалён.')
            elif choice == '3':
                team.show()
            elif choice == '4':
                print_pokemon(team.find(input('Имя покемона: ')), show_stats=True)
            elif choice == '5':
                first = input('Первый покемон: ')
                second = input('Второй покемон: ')
                winner, log = team.battle(first, second)
                print('\n'.join(log))
                print(f'Победитель: {winner}')
            else:
                print('Выберите пункт от 0 до 5.')
        except (ValueError, KeyError, requests.RequestException) as error:
            print(f'Ошибка: {error}')


if __name__ == '__main__':
    main()
