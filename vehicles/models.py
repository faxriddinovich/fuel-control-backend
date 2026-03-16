from django.db import models
from django.conf import settings
from django.core.validators import RegexValidator

User = settings.AUTH_USER_MODEL


class Car(models.Model):

    model = models.CharField(max_length=255)

    plate_regex = RegexValidator(
        regex=r'^(\d{2}[A-Z]\d{3}[A-Z]{2})|(\d{2}\d{3}[A-Z]{3})$',
        message="Invalid plate format. Must be Private (01A777AA) or Legal (01123ABC)."
    )

    plate_number = models.CharField(
        validators=[plate_regex],
        max_length=8,
        unique=True
    )

    is_legal_entity = models.BooleanField(default=False)

    def save(self, *args, **kwargs):
        import re
        if re.match(r'^\d{2}\d{3}[A-Z]{3}$', self.plate_number):
            self.is_legal_entity = True
        super().save(*args, **kwargs)

    driver = models.ForeignKey(
        "drivers.Driver",
        on_delete=models.SET_NULL,
        null=True
    )

    volume = models.PositiveIntegerField(default=0)

    daily_fuel_limit = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=160
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    is_deleted = models.BooleanField(default=False)

    org = models.ForeignKey(
        "organizations.Organization",
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    odometer = models.IntegerField(default=0)

    fuel_type = models.CharField(max_length=255, default="Diesel")

    consumption = models.FloatField(default=0)
