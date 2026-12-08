from celery import shared_task
import requests
from django.core.mail import send_mail
from django.conf import settings
from django.core.cache import cache
from .models import get_popular_tags, get_best_users


@shared_task
def send_answer_notification(question_title, answer_content, author_username, recipient_email):
    subject = f'Новый ответ на ваш вопрос: {question_title}'
    message = f'Пользователь {author_username} ответил на ваш вопрос:\n\n{answer_content}'

    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [recipient_email],
        fail_silently=False,
    )
    return f"Письмо отправлено на {recipient_email}"


@shared_task
def update_sidebar_cache():
    tags = get_popular_tags()
    users = get_best_users()

    cache.set('popular_tags', tags, timeout=3600)
    cache.set('best_users', users, timeout=3600)

    return "Кеш сайдбара обновлен"

@shared_task
def notify_centrifugo(question_id, answer_text, author_username, author_id):
    url = "http://centrifugo:8000/api/publish"
    payload = {
        "channel": f"user:{author_id}",
        "data": {
            "text": answer_text,
            "author": author_username,
            "question_id": question_id
        }
    }
    headers = {
        "Content-Type": "application/json",
        "Authorization": "apikey my_secret_api_key"
    }
    try:
        requests.post(url, json=payload, headers=headers)
        return f"Отправлено в Centrifugo для пользователя {author_id}"
    except Exception as e:
        return f"Ошибка Centrifugo: {e}"