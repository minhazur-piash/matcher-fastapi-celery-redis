import os
from dotenv import load_dotenv
from celery import Celery

load_dotenv()

celery_app = Celery(
    'celery_worker',
    broker=os.getenv('CELERY_BROKER_URL', None),
    backend=os.getenv('CELERY_RESULT_BACKEND', None),
)
