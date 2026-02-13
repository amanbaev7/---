from rest_framework.routers import DefaultRouter
from .views import AppointmentViewSet, QuickRequestViewSet

router = DefaultRouter()

router.register("", AppointmentViewSet, basename="appointments")
router.register("quick-requests", QuickRequestViewSet, basename="quick-requests")

urlpatterns = router.urls
