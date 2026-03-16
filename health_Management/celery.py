import os 
from celery import Celery


os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'health_Management.settings')

app = Celery('health_Management')

app.config_from_object('django.conf:settings', namespace='CELERY')


app.autodiscover_tasks()