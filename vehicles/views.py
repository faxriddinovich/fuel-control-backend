from rest_framework.generics import get_object_or_404
from rest_framework.response import Response
from rest_framework.views import APIView

from accounts.models import User
from drivers.models import Driver
from organizations.models import Organization
from vehicles.models import Car
from vehicles.permissions import IsAdminOrDriver, CreateOrUpdateCarPermission, IsOrgStuff
from vehicles.serializers import CarSerializer, CarCreateSerializer


# Create your views here.
class CarListApiView(APIView):
    permission_classes = [IsOrgStuff]

    def get(self, request, pk):
        driver = get_object_or_404(Driver, user=pk)
        cars = (
            Car.objects
            .filter(driver=driver, is_deleted=False)
            .select_related("driver")
        )

        serializer = CarSerializer(cars, many=True)

        return Response(serializer.data)


class CarCreateApiView(APIView):
    permission_classes = [CreateOrUpdateCarPermission]

    def post(self, request, pk):
        serializer = CarCreateSerializer(data=request.data)

        serializer.is_valid(raise_exception=True)

        driver = get_object_or_404(Driver, user=pk)

        org = (
            request.user.org
            if request.user.role == "OPERATOR"
            else get_object_or_404(Organization, admin=request.user)
        )

        serializer.save(
            org=org,
            driver=driver
        )

        return Response(serializer.data, status=201)


class CarUpdateApiView(APIView):
    permission_classes = [CreateOrUpdateCarPermission]

    def put(self, request, pk):
        car = get_object_or_404(Car, id=pk, is_deleted=False)

        serializer = CarCreateSerializer(
            car,
            data=request.data,
            partial=True
        )

        serializer.is_valid(raise_exception=True)

        serializer.save()

        return Response(serializer.data)


class CarDeleteApiView(APIView):
    permission_classes = [CreateOrUpdateCarPermission]

    def delete(self, request, pk):
        car = get_object_or_404(Car, id=pk, is_deleted=False)

        car.is_deleted = True
        car.save()

        return Response({
            "message": "Car deleted successfully"
        })


class OrgCarsListApiView(APIView):
    permission_classes = [IsOrgStuff]

    def get(self, request):
        org_id = get_object_or_404(Organization, admin=request.user) if request.user.role in ["ADMIN",
                                                                                              "SUPER_ADMIN"] else request.user.org
        cars = (
            Car.objects
            .filter(org=org_id, is_deleted=False)
            .select_related("driver")
        )

        serializer = CarSerializer(cars, many=True)

        return Response(serializer.data)
