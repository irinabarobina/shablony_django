"""Проверки без интернета: python -m unittest test_api -v."""
import unittest
from unittest.mock import patch, Mock
from pokemon_api import get_pokemon, get_pokemon_list
from pokemon_team import PokemonTeam
from catalog.dog_api import get_all_breeds, get_dog_image


def example(name='pikachu'):
    return {'name': name, 'types': ['electric'], 'weight': 6, 'height': .4,
            'abilities': ['static'], 'stats': {'hp': 35, 'attack': 55,
                                                'defense': 40, 'speed': 90}}


class ApiTests(unittest.TestCase):
    @patch('pokemon_api.requests.get')
    def test_list(self, get):
        get.return_value.json.return_value = {'results': [{'name': str(i)} for i in range(20)]}
        self.assertEqual(len(get_pokemon_list()), 20)
        self.assertEqual(get.call_args.kwargs['params'], {'limit': 20, 'offset': 0})

    @patch('pokemon_api.requests.get')
    def test_details(self, get):
        get.return_value.status_code = 200
        get.return_value.json.return_value = {
            'name': 'clefairy', 'weight': 75, 'height': 6,
            'types': [{'type': {'name': 'fairy'}}],
            'abilities': [{'ability': {'name': 'cute-charm'}}],
            'stats': [{'stat': {'name': 'hp'}, 'base_stat': 70}],
        }
        result = get_pokemon(' Clefairy ')
        self.assertEqual((result['weight'], result['height']), (7.5, .6))
        self.assertEqual(result['types'], ['fairy'])
        self.assertEqual(result['abilities'], ['cute-charm'])

    @patch('pokemon_api.requests.get')
    def test_not_found(self, get):
        get.return_value.status_code = 404
        with self.assertRaises(ValueError):
            get_pokemon('missing')

    @patch('catalog.dog_api.requests.get')
    def test_breeds(self, get):
        get.return_value.json.return_value = {'status': 'success', 'message': {'hound': ['afghan'], 'chow': []}}
        self.assertEqual(get_all_breeds(), ['chow', 'hound', 'hound/afghan'])

    @patch('catalog.dog_api.requests.get')
    def test_image(self, get):
        get.return_value.json.return_value = {'status': 'success', 'message': 'https://images.dog.ceo/test.jpg'}
        self.assertEqual(get_dog_image('chow'), 'https://images.dog.ceo/test.jpg')
        self.assertTrue(get.call_args.args[0].endswith('/breed/chow/images/random'))


class TeamTests(unittest.TestCase):
    @patch('pokemon_team.get_pokemon', side_effect=example)
    def test_add_find_remove(self, get):
        team = PokemonTeam()
        team.add('pikachu')
        self.assertEqual(team.find('PIKACHU')['name'], 'pikachu')
        with self.assertRaises(ValueError):
            team.add('pikachu')
        team.remove('pikachu')
        self.assertFalse(team.members)
        with self.assertRaises(ValueError):
            team.find('pikachu')

    @patch('pokemon_team.get_pokemon', side_effect=example)
    def test_battle(self, get):
        team = PokemonTeam()
        team.add('pikachu')
        team.add('raichu')
        winner, log = team.battle('pikachu', 'raichu')
        self.assertEqual(winner, 'pikachu')
        self.assertTrue(log)
        self.assertEqual(team.find('raichu')['stats']['hp'], 35)
        with self.assertRaises(ValueError):
            team.battle('pikachu', 'pikachu')


if __name__ == '__main__':
    unittest.main()
