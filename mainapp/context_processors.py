from django.core.cache import cache
from .models import get_popular_tags, get_best_users


def sidebar_data(request):
    tags = cache.get('popular_tags')
    users = cache.get('best_users')

    if tags is None:
        tags = get_popular_tags()
        cache.set('popular_tags', tags, timeout=3600)

    if users is None:
        users = get_best_users()
        cache.set('best_users', users, timeout=3600)

    return {
        'sidebar_tags': tags,
        'sidebar_users': users,
    }