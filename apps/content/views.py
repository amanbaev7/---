from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from .models import Case, Review, VirtualTour
from .serializers import CaseSerializer, ReviewSerializer, VirtualTourSerializer


class CaseViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Case.objects.filter(is_published=True)
    serializer_class = CaseSerializer
    permission_classes = [AllowAny]
    lookup_field = "slug"



class ReviewViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Review.objects.filter(is_published=True)
    serializer_class = ReviewSerializer
    permission_classes = [AllowAny]

class VirtualTourViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = VirtualTour.objects.filter(is_active=True)
    serializer_class = VirtualTourSerializer
    permission_classes = [AllowAny]
