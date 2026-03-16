from rest_framework import serializers

from fuel.models import FuelRequest, FuelLog


class FuelRequestSerializer(serializers.ModelSerializer):
    driver_name = serializers.ReadOnlyField(source="driver.user.get_full_name")
    plate_number = serializers.ReadOnlyField(source="car.plate_number")
    car_model = serializers.ReadOnlyField(source="car.model")

    class Meta:
        model = FuelRequest
        fields = [
            "id",
            "driver_name",
            "plate_number",
            "car_model",
            "status",
            "created_at",
            "requested_amount"
        ]


class FuelLogSerializer(serializers.ModelSerializer):
    car_plate_number = serializers.ReadOnlyField(source="vehicle.plate_number")
    car_model = serializers.ReadOnlyField(source="vehicle.model")

    driver_name = serializers.ReadOnlyField(source="driver.user.get_full_name")

    created_user = serializers.ReadOnlyField(source="created_by.get_full_name")

    class Meta:
        model = FuelLog
        fields = [
            "id",
            "amount",
            "car_plate_number",
            "car_model",
            "driver_name",
            "created_at",
            "created_user",
        ]