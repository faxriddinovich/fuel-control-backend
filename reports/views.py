from collections import defaultdict

from django.db.models.functions import TruncDate, Rank
from rest_framework.response import Response
from rest_framework.views import APIView
from django.utils import timezone
from datetime import timedelta
from django.db.models import Sum, Window, F

from accounts.models import User
from fuel.models import FuelLog
from organizations.models import Organization
from trip_sheets.models import TripSheet
from vehicles.models import Car


class DashboardStatsApiView(APIView):

    def get(self, request):
        org = Organization.objects.filter(admin=request.user).first() if request.user.role == "ADMIN" else request.user.org

        last_30_days = timezone.now() - timedelta(days=30)

        total_employees = User.objects.filter(
            is_deleted=False,
            org=org
        ).count()

        total_cars = Car.objects.filter(
            is_deleted=False,
            org=org
        ).count()

        trips_last_30 = TripSheet.objects.filter(
            organization=org,
            created_at__gte=last_30_days,
            is_deleted=False
        ).count()

        avg_daily_trips = trips_last_30 / 30

        fuel_last_30 = FuelLog.objects.filter(
            vehicle__org=org,
            created_at__gte=last_30_days
        ).aggregate(total=Sum("amount"))["total"] or 0

        avg_daily_fuel = fuel_last_30 / 30
        organization = Organization.objects.filter(admin=request.user).first() if request.user.role == "ADMIN" else request.user.org
        fuel_by_driver_day = (
            FuelLog.objects
            .filter(
                vehicle__org=organization,
                created_at__gte=last_30_days
            )
            .annotate(day=TruncDate("created_at"))
            .values(
                "day",
                "trip_sheet__driver__user__first_name",
                "trip_sheet__driver__user__last_name"
            )
            .annotate(total_fuel=Sum("amount"))
        )

        fuel_ranked = fuel_by_driver_day.annotate(
            rank=Window(
                expression=Rank(),
                partition_by=[F("day")],
                order_by=F("total_fuel").desc()
            )
        ).filter(rank__lte=5)

        chart_data = defaultdict(list)

        for row in fuel_ranked:
            driver = f"{row['trip_sheet__driver__user__first_name']} {row['trip_sheet__driver__user__last_name']}"

            chart_data[str(row["day"])].append({
                "driver": driver,
                "fuel": float(row["total_fuel"])
            })

        chart_data = [
            {"date": day, "drivers": drivers}
            for day, drivers in chart_data.items()
        ]

        return Response({
            "total_employees": total_employees,
            "total_cars": total_cars,
            "avg_daily_trips": round(avg_daily_trips, 2),
            "avg_daily_fuel": round(avg_daily_fuel, 2),
            "drivers_chart": chart_data
        })
