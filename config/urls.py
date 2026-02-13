from django.contrib import admin
from rest_framework.routers import DefaultRouter
from apps.appointments.views import AppointmentViewSet
from apps.clinic.views import DoctorViewSet
from apps.services.views import ServiceViewSet

router = DefaultRouter()
router.register("appointments", AppointmentViewSet, basename="appointments")
router.register("doctors", DoctorViewSet)
router.register("services", ServiceViewSet)

urlpatterns = router.urls

from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from django.urls import path

urlpatterns += [
    path("admin/", admin.site.urls),
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
]