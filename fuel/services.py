from django.db.models import Sum
from datetime import date
from .models import FuelTransaction


def get_today_fuel(car):
    total = FuelTransaction.objects.filter(
        car=car,
        created_at__date=date.today()
    ).aggregate(total=Sum("amount"))["total"]

    return total or 0
