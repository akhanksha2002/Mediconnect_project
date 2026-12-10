
from django.db import models
from accounts.models import UserProfile


class DoctorRecommendation(models.Model):

    patient = models.ForeignKey(
        UserProfile,
        on_delete=models.CASCADE,
        related_name='recommendations'
    )

    symptoms = models.TextField()

    suggested_specialization = models.CharField(
        max_length=100
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.suggested_specialization
