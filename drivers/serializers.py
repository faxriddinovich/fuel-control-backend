from rest_framework import serializers

from accounts.models import User
from accounts.serializers import UserListSerializer
from drivers.models import Driver
from vehicles.serializers import CarSerializer


class DriverListSerializer(UserListSerializer):
    license_number = serializers.CharField(
        source="driver.license_number",
        read_only=True
    )

    phone_number = serializers.CharField(
        source="user.phone_number",
        read_only=True
    )

    cars = CarSerializer(
        source="driver.car",
        many=True,
        read_only=True
    )

    class Meta:
        model = User
        fields = [
            "id",
            "license_number",
            "phone_number",
            "full_name",
            "username",
            "cars"
        ]


class DriverCreateOrUpdateSerializer(serializers.ModelSerializer):
    license_number = serializers.CharField()

    class Meta:
        model = Driver
        fields = ['license_number']
