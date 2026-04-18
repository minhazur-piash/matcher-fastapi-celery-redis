import os
import time

import celery
from dotenv import load_dotenv
from celery import Celery, Task

load_dotenv()

celery_app = Celery(
    'celery_worker',
    broker=os.getenv('CELERY_BROKER_URL', 'redis://localhost:6379/0'),
    backend=os.getenv('CELERY_RESULT_BACKEND', 'redis://localhost:6379/0'),
)

# Configure Celery
celery_app.conf.update(
    task_serializer=os.getenv('CELERY_TASK_SERIALIZER', 'json'),
    result_serializer=os.getenv('CELERY_RESULT_SERIALIZER', 'json'),
    accept_content=eval(os.getenv('CELERY_ACCEPT_CONTENT', '["json"]')),
    timezone=os.getenv('CELERY_TIMEZONE', 'UTC'),
    enable_utc=os.getenv('CELERY_ENABLE_UTC', 'True').lower() == 'true',
)


@celery_app.task(name='tasks.find_matching_providers')
def find_matching_providers(message: dict):
    time.sleep(30)
    with open('log_celery.txt', 'a') as f:
        f.write(f"{message}\n")

    return f"Task completed: {message}"
