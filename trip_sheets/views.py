from django.utils.dateparse import parse_datetime
from rest_framework.generics import get_object_or_404
from rest_framework.response import Response
from django.utils import timezone
from rest_framework.views import APIView
from django.db import transaction

from drivers.models import Driver
from fuel.models import FuelLog, FuelRequest
from trip_sheets.models import TripSheet
from trip_sheets.permissions import CanViewTripSheets, IsOperator
from trip_sheets.serializers import TripSheetListSerializer, TripSheetCreateSerializer
from trip_sheets.utils import generate_trip_number
from django.db.models import Sum, Q


class TripSheetListApiView(APIView):
    permission_classes = [CanViewTripSheets]

    def get(self, request):
        is_driver = None
        if request.user.role == "DRIVER":
            is_driver = True
        trips = (
            TripSheet.objects
            .filter(vehicle__is_deleted=False)
            .select_related(
                "vehicle",
                "driver",
                "driver__user"
            ).order_by("-created_at")
        )
        if is_driver:
            driver = Driver.objects.get(user=request.user)
            trips = trips.filter(driver=driver)
        search = request.query_params.get("search")
        status = request.query_params.get("status")

        if search:
            trips = trips.filter(
                Q(driver__user__first_name__icontains=search) |
                Q(driver__user__last_name__icontains=search)
            )

        if status:
            trips = trips.filter(status=status)

        serializer = TripSheetListSerializer(trips, many=True)

        return Response(serializer.data)


class TripSheetCreateApiView(APIView):
    permission_classes = [IsOperator]

    @transaction.atomic
    def post(self, request):
        serializer = TripSheetCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        vehicle = serializer.validated_data["vehicle"]
        fuel_amount = serializer.validated_data.get("fuel_amount", 0)
        user = serializer.validated_data["driver"]

        driver = get_object_or_404(Driver, user=user, is_deleted=False)

        # Active Trip Sheet Check
        if TripSheet.objects.filter(driver=driver, end_odometer__isnull=True, is_deleted=False).exists():
            return Response(
                {"message": "Driver has an unfinished trip sheet.", "code": "active_trip_exists"},
                status=400
            )

        today_fuel = FuelLog.objects.filter(
            vehicle=vehicle,
            created_at__date=timezone.now().date()
        ).aggregate(total=Sum("amount"))["total"] or 0

        daily_limit = vehicle.daily_fuel_limit
        total_after_fill = today_fuel + fuel_amount
        approved_request = None
        if total_after_fill > daily_limit:
            approved_request = FuelRequest.objects.filter(
                car=vehicle,
                driver=driver,
                status="APPROVED",
                is_deleted=False
            ).first()

            if not approved_request:
                return Response(
                    {"message": "Daily fuel limit exceeded.", "code": "fuel_limit_exceeded"},
                    status=400
                )

        trip = TripSheet.objects.create(
            number=generate_trip_number(),
            organization=request.user.org,
            vehicle=vehicle,
            driver=driver,
            start_odometer=serializer.validated_data["start_odometer"],
            created_by=request.user
        )

        if approved_request:
            approved_request.status = "COMPLETED"
            approved_request.save()

        if fuel_amount:
            FuelLog.objects.create(
                vehicle=vehicle,
                trip_sheet=trip,
                amount=fuel_amount,
                created_by=request.user,
                driver=driver,
                org=request.user.org
            )

        return Response({
            "trip_sheet_id": trip.id,
            "number": trip.number
        }, status=201)


class TripSheetCloseApiView(APIView):
    permission_classes = [IsOperator]

    @transaction.atomic
    def post(self, request, pk):
        trip = get_object_or_404(
            TripSheet,
            id=pk,
            status="ACTIVE",
            is_deleted=False
        )

        end_odometer = request.data.get("end_odometer")

        if float(end_odometer) < trip.start_odometer:
            return Response(
                {"error": "End odometer cannot be less than start"},
                status=400
            )

        trip.end_odometer = float(end_odometer)
        trip.end_time = parse_datetime(request.data.get("end_time"))
        trip.distance = float(end_odometer) - float(trip.start_odometer)
        trip.status = "CLOSED"
        trip.save()

        distance = trip.distance

        return Response({
            "trip_sheet": trip.number,
            "distance": distance
        })
