from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator, RegexValidator
from django.db import models
from django.utils import timezone


phone_validator = RegexValidator(
    regex=r'^\d{8}$',
    message='Le numéro de téléphone doit contenir exactement 8 chiffres.',
)


def validate_past_date(value):
    """Vérifie que la date est strictement antérieure à la date du jour."""
    if value >= timezone.localdate():
        raise ValidationError('La date de naissance doit être antérieure à la date du jour.')


class User(AbstractUser):
    pass


class Specialty(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        verbose_name_plural = 'Specialties'

    def __str__(self):
        return self.name


class Doctor(User):
    license_number = models.CharField(
        max_length=6,
        unique=True,
        validators=[MinLengthValidator(6)],
    )
    phone = models.CharField(
        max_length=8,
        validators=[phone_validator],
    )
    specialties = models.ManyToManyField(Specialty, related_name='doctors')

    def __str__(self):
        full_name = self.get_full_name()
        return f"Dr. {full_name}" if full_name else f"Dr. {self.username}"


class Patient(User):
    national_id = models.CharField(
        max_length=8,
        unique=True,
        validators=[
            RegexValidator(
                regex=r'^\d{8}$',
                message='Le numéro de CIN doit contenir exactement 8 chiffres.',
            )
        ],
    )
    phone = models.CharField(
        max_length=8,
        validators=[phone_validator],
    )
    birth_date = models.DateField(validators=[validate_past_date])

    def __str__(self):
        return self.get_full_name() or self.username
