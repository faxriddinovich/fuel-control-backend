from django.db import models


class Driver(models.Model):
    user = models.OneToOneField(
        "accounts.User",
        on_delete=models.CASCADE,
    )

    license_number = models.CharField(max_length=50)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    is_deleted = models.BooleanField(default=False)

    def __str__(self):
        return self.user


