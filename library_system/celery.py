import os
from celery import Celery
from celery.schedules import crontab

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "library_system.settings")

app = Celery("library_system")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()


CELERY_BEAT_SCHEDULE = {
    "task_name": {
        "task": "libary.tasks.check_overdue_loans",
        "schedule": crontab(minute=0, hour=4),  # Run daily at 4 everyday
    },
}
