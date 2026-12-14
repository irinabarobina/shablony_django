"""Пользовательские фильтры шаблонов Django."""
from django import template

register = template.Library()


@register.filter
def format_currency(value):
    """Добавляет обозначение рублей к цене книги."""
    return f'{value} ₽'
