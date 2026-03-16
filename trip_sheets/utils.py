from .models import TripSheet


def generate_trip_number():
    last = TripSheet.objects.order_by("-id").first()

    if not last:
        return "TS-0001"

    last_number = int(last.number.split("-")[-1])

    new_number = last_number + 1

    return f"TS-{new_number:04d}"
