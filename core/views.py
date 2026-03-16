from datetime import date

from rest_framework.response import Response
from rest_framework.views import APIView
from vehicles.models import Car

from drivers.models import Driver
from fuel.models import FuelLog
from trip_sheets.models import TripSheet


class DashboardAPIView(APIView):

    def get(self, request):

        data = {
            "vehicles": Car.objects.count(),
            "drivers": Driver.objects.count(),
            "active_trip_sheets": TripSheet.objects.filter(status="ACTIVE").count(),
            "fuel_today": FuelLog.objects.filter(
                filled_at__date=date.today()
            ).count()
        }

        return Response(data)