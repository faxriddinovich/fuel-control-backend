from django.db import models

# Create your models here.
from django.db import models

from accounts.models import User


class Organization(models.Model):
    name = models.CharField(max_length=255)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    is_deleted = models.BooleanField(default=False)

    admin = models.OneToOneField(User, null=True, on_delete=models.SET_NULL)

    def __str__(self):
        return self.name
