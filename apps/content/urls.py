from apps.content.views import CaseViewSet, ReviewViewSet, VirtualTourViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()

router.register("cases", CaseViewSet)
router.register("reviews", ReviewViewSet)
router.register("virtual-tour", VirtualTourViewSet)

urlpatterns = router.urls