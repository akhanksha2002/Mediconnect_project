
from django.db import models
from accounts.models import UserProfile


class Notification(models.Model):

    NOTIFICATION_TYPES = [
        ('appointment', 'Appointment'),
        ('reminder', 'Reminder'),
        ('cancellation', 'Cancellation'),
        ('queue', 'Queue Update'),
    ]

    user = models.ForeignKey(
        UserProfile,
        on_delete=models.CASCADE,
        related_name='notifications'
    )

    title = models.CharField(max_length=150)
    message = models.TextField()

    notification_type = models.CharField(
        max_length=30,
        choices=NOTIFICATION_TYPES
    )

    is_read = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
