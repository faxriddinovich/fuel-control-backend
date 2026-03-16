from rest_framework import serializers
from .models import Car


class CarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Car
        fields = ["id", "plate_number", "model", "volume", "fuel_type", "daily_fuel_limit", "consumption"]


class CarCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Car
        fields = [
            "daily_fuel_limit",
            "plate_number",
            "model",
            "volume",
            "fuel_type",
            "consumption",
        ]
