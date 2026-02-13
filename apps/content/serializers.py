from rest_framework import serializers
from .models import Case, Review, VirtualTour


class CaseSerializer(serializers.ModelSerializer):

    class Meta:
        model = Case
        fields = "__all__"



class ReviewSerializer(serializers.ModelSerializer):

    class Meta:
        model = Review
        fields = "__all__"

class VirtualTourSerializer(serializers.ModelSerializer):

    class Meta:
        model = VirtualTour
        fields = "__all__"