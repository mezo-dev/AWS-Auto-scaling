from datetime import datetime
from uuid import uuid4

from django.db import models


class Tasks(models.Model):
    class TaskStatus(models.TextChoices):
        ACTIVE = "Active", "Active"
        PENDING = "Pending", "Pending"
        WAITING = "Waiting", "Waiting"
        TERMINATED = "Terminated", "Terminated"

    task_id = models.UUIDField(default=uuid4, primary_key=True, editable=False)
    name = models.CharField(max_length=255, db_index=True)
    status = models.CharField(
        max_length=10, choices=TaskStatus.choices, default=TaskStatus.PENDING
    )
    created_at = models.DateTimeField(default=datetime.now)

    class Meta:
        db_table = "Tasks"

    def __str__(self):
        return self.name
