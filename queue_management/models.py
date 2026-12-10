
from django.db import models
from appointments.models import Appointment


class QueueEntry(models.Model):

    appointment = models.OneToOneField(
        Appointment,
        on_delete=models.CASCADE,
        related_name='queue_entry'
    )

    queue_position = models.PositiveIntegerField()

    average_consultation_time = models.PositiveIntegerField(
        default=15,
        help_text="Average consultation time in minutes"
    )

    estimated_waiting_time = models.PositiveIntegerField(
        default=0,
        help_text="Estimated waiting time in minutes"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Queue Position: {self.queue_position}"
