from django import template

register = template.Library()

@register.filter
def split(value, arg):
    """Splits a string by the given delimiter. Usage: {{ "a,b,c"|split:"," }}"""
    return value.split(arg)
