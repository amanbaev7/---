from apps.clinic.views import ClinicViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register("clinic", ClinicViewSet)

urlpatterns = router.urls