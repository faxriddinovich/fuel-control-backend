from rest_framework.generics import get_object_or_404
from rest_framework.response import Response
from rest_framework.views import APIView

from drivers.models import Driver
from fuel.models import FuelRequest, FuelLog
from fuel.permissions import IsOperatorOrDriver, IsAdmin, CanViewFuelLogs
from fuel.serializers import FuelRequestSerializer, FuelLogSerializer
from organizations.models import Organization
from vehicles.models import Car


class FuelRequestListApiView(APIView):
    permission_classes = [IsAdmin]

    def get(self, request):
        organization = Organization.objects.filter(admin=request.user).first()
        fuel_requests = FuelRequest.objects.filter(is_deleted=False, org=organization).select_related("car", "driver").order_by("-created_at")

        serializer = FuelRequestSerializer(fuel_requests, many=True)

        return Response(serializer.data)


class FuelRequestCreateApiView(APIView):
    permission_classes = [IsOperatorOrDriver]

    def post(self, request):

        car_id = request.data.get("car")
        amount = request.data.get("requested_amount")
        driver_id = request.data.get("driver")

        if not car_id or not amount or not driver_id:
            return Response(
                {"error": "car, driver and requested_amount required"},
                status=400
            )

        car = get_object_or_404(Car, id=car_id, is_deleted=False)

        driver = get_object_or_404(Driver, user=driver_id)

        org = request.user.org

        if car.org != org:
            return Response(
                {"error": "Car does not belong to your organization"},
                status=403
            )

        fuel_request = FuelRequest.objects.create(
            org=org,
            car=car,
            driver=driver,
            requested_amount=amount
        )

        return Response(
            {
                "message": "Fuel request created",
                "id": fuel_request.id
            },
            status=201
        )


class FuelRequestApproveApiView(APIView):
    permission_classes = [IsAdmin]

    def post(self, request, pk):
        req = get_object_or_404(FuelRequest, id=pk)

        req.status = request.data.get("status")

        req.save()

        return Response({"status": req.status})


from django.db.models import Sum
from rest_framework.response import Response
from rest_framework.views import APIView


class FuelLogListApiView(APIView):
    permission_classes = [CanViewFuelLogs]

    def get(self, request):
        organization = Organization.objects.filter(
            admin=request.user
        ).first() if request.user.role == "ADMIN" else request.user.org

        queryset = (
            FuelLog.objects
            .filter(is_deleted=False, org=organization)
            .select_related("vehicle", "driver", "created_by")
            .order_by("-created_at")
        )

        total_data = queryset.aggregate(total=Sum("amount"))
        total_amount = total_data["total"] or 0

        serializer = FuelLogSerializer(queryset, many=True)

        return Response({
            "total_amount": total_amount,
            "loglist": serializer.data
        })
