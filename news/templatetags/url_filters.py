from django import template
from urllib.parse import urlparse, urlunparse

register = template.Library()

@register.filter
def secure_url(value):
    """Ensure the URL uses https. If scheme is missing or http, replace with https."""
    if not value:
        return value
    parsed = urlparse(value)
    scheme = parsed.scheme or 'https'
    if scheme == 'http':
        scheme = 'https'
    return urlunparse(parsed._replace(scheme=scheme))
