from django.db import models
from config import settings


# Create your models here.
class FuelTransaction(models.Model):
    car = models.ForeignKey(
        "vehicles.Car",
        on_delete=models.CASCADE
    )

    driver = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    is_deleted = models.BooleanField(default=False)


class FuelRequest(models.Model):
    STATUS_CHOICES = [
        ("PENDING", "Pending"),
        ("APPROVED", "Approved"),
        ("REJECTED", "Rejected"),
        ("COMPLETED", "Completed"),
    ]

    car = models.ForeignKey(
        "vehicles.Car",
        on_delete=models.CASCADE
    )

    driver = models.ForeignKey(
        "drivers.Driver",
        on_delete=models.SET_NULL,
        null=True
    )

    requested_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="PENDING"
    )

    org = models.ForeignKey(
        "organizations.Organization",
        on_delete=models.SET_NULL,
        null=True,
        default=None,
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    is_deleted = models.BooleanField(default=False)


class FuelLog(models.Model):
    vehicle = models.ForeignKey(
        "vehicles.Car",
        on_delete=models.CASCADE
    )

    trip_sheet = models.ForeignKey(
        "trip_sheets.TripSheet",
        on_delete=models.CASCADE,
        related_name="fuel_logs",
        null=True,
        blank=True
    )

    driver = models.ForeignKey(
        "drivers.Driver",
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    created_at = models.DateTimeField(auto_now_add=True)

    created_by = models.ForeignKey(
        "accounts.User",
        on_delete=models.SET_NULL,
        null=True
    )

    is_deleted = models.BooleanField(default=False)

    org = models.ForeignKey(
        "organizations.Organization",
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
