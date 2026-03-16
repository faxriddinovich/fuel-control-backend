from django.db import models


# Create your models here.
class TripSheet(models.Model):
    STATUS = (
        ("ACTIVE", "Active"),
        ("CLOSED", "Closed")
    )

    number = models.CharField(
        max_length=20,
        unique=True
    )

    organization = models.ForeignKey(
        "organizations.Organization",
        on_delete=models.CASCADE
    )

    vehicle = models.ForeignKey(
        "vehicles.Car",
        on_delete=models.CASCADE
    )

    driver = models.ForeignKey(
        "drivers.Driver",
        on_delete=models.CASCADE
    )

    start_odometer = models.IntegerField()

    end_odometer = models.IntegerField(
        null=True,
        blank=True
    )

    distance = models.FloatField(default=0)

    start_time = models.DateTimeField(auto_now_add=True)

    end_time = models.DateTimeField(
        null=True,
        blank=True
    )

    status = models.CharField(
        max_length=10,
        choices=STATUS,
        default="ACTIVE"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    created_by = models.ForeignKey(
        "accounts.User",
        on_delete=models.SET_NULL,
        null=True
    )

    is_deleted = models.BooleanField(default=False)
