from rest_framework import serializers
from .models import Doctor, Clinic


class DoctorSerializer(serializers.ModelSerializer):

    class Meta:
        model = Doctor
        fields = [
            "id",
            "full_name",
            "specialization",
            "experience_years",
            "bio",
            "photo",
        ]

class ClinicSerializer(serializers.ModelSerializer):

    class Meta:
        model = Clinic
        fields = "__all__"