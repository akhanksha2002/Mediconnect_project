
from django.db import models
from accounts.models import UserProfile


class Clinic(models.Model):
    clinic_name = models.CharField(max_length=150)
    address = models.TextField()
    contact_number = models.CharField(max_length=15)

    def __str__(self):
        return self.clinic_name


class Doctor(models.Model):

    SPECIALIZATION_CHOICES = [
        ('Cardiologist', 'Cardiologist'),
        ('Dermatologist', 'Dermatologist'),
        ('Neurologist', 'Neurologist'),
        ('Pediatrician', 'Pediatrician'),
        ('Orthopedic', 'Orthopedic'),
        ('General Physician', 'General Physician'),
        ('ENT Specialist', 'ENT Specialist'),
        ('Gynecologist', 'Gynecologist'),
    ]

    user = models.OneToOneField(
        UserProfile,
        on_delete=models.CASCADE
    )

    specialization = models.CharField(
        max_length=100,
        choices=SPECIALIZATION_CHOICES
    )

    qualification = models.CharField(max_length=100)
    experience = models.PositiveIntegerField(default=0)
    consultation_fee = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    clinic = models.ForeignKey(
        Clinic,
        on_delete=models.CASCADE,
        related_name='doctors'
    )

    available = models.BooleanField(default=True)

    def __str__(self):
        return f"Dr. {self.user.user.username} - {self.specialization}"
