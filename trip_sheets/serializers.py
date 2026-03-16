from django.db import models
from rest_framework import serializers

from accounts.models import User
from trip_sheets.models import TripSheet


class TripSheetListSerializer(serializers.ModelSerializer):
    plate_number = serializers.CharField(source="vehicle.plate_number")
    model = serializers.CharField(source="vehicle.model")
    fuel_type = serializers.CharField(source="vehicle.fuel_type")
    volume = serializers.IntegerField(source="vehicle.volume")
    daily_fuel_limit = serializers.DecimalField(
        source="vehicle.daily_fuel_limit",
        max_digits=10,
        decimal_places=2
    )

    driver_name = serializers.CharField(source="driver.user.first_name")
    driver_lastname = serializers.CharField(source="driver.user.last_name")
    given_fuel_amount = serializers.SerializerMethodField()
    class Meta:
        model = TripSheet
        fields = [
            "id",
            "number",
            "plate_number",
            "fuel_type",
            "volume",
            "daily_fuel_limit",
            "driver_name",
            "driver_lastname",
            "start_odometer",
            "end_odometer",
            "start_time",
            "end_time",
            "status",
            "given_fuel_amount",
            "distance",
            "model"
        ]

    def get_given_fuel_amount(self, obj):
        fuel = obj.fuel_logs.aggregate(total=models.Sum("amount"))

        return fuel["total"] or 0


class TripSheetCreateSerializer(serializers.ModelSerializer):

    fuel_amount = serializers.DecimalField(
        max_digits=10,
        decimal_places=2,
        required=False
    )
    driver = serializers.PrimaryKeyRelatedField(queryset=User.objects.all())

    class Meta:
        model = TripSheet
        fields = [
            "vehicle",
            "driver",
            "start_odometer",
            "fuel_amount"
        ]