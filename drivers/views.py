from django.db.models import Q
from rest_framework.response import Response
from rest_framework.views import APIView

from accounts.models import User
from accounts.permissions import IsAdminOrSuperAdmin, CanGetDriversByOrg
from drivers.models import Driver
from drivers.serializers import DriverListSerializer, DriverCreateOrUpdateSerializer
from organizations.models import Organization


class DriverListAPIView(APIView):
    permission_classes = [CanGetDriversByOrg]

    def get(self, request):

        user = request.user

        search = request.query_params.get("search")
        organization = Organization.objects.filter(admin=user).first() if user.role == "ADMIN" else user.org
        queryset = (User.objects.filter(
            is_deleted=False,
            role="DRIVER",
            org=organization
        ).select_related("driver"))

        if search:
            queryset = queryset.filter(
                Q(first_name__icontains=search) |
                Q(last_name__icontains=search)
            )

        serializer = DriverListSerializer(queryset, many=True)

        return Response(serializer.data)


class DriverCreateOrUpdateAPIView(APIView):
    permission_classes = [IsAdminOrSuperAdmin]

    def post(self, request):
        user_id = request.data.get("id")
        license_number = request.data.get("license_number")

        user = User.objects.get(id=user_id)

        driver, created = Driver.objects.update_or_create(
            user=user,
            defaults={
                "license_number": license_number
            }
        )

        serializer = DriverCreateOrUpdateSerializer(driver)

        return Response(serializer.data)
