# backend/store/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import api, api_views

router = DefaultRouter()
router.register("users", api.UserViewSet)
router.register("document-types", api.DocumentTypeViewSet)
router.register("documents", api.DocumentViewSet)
router.register("products", api.ProductViewSet)
router.register("trips", api.DailyTripViewSet)
router.register("trip-bookings", api.TripBookingViewSet)
router.register("equipment", api.EquipmentViewSet)
router.register("rentals", api.EquipmentRentalViewSet)
router.register("courses", api.CourseViewSet)
router.register("enrollments", api.CourseEnrollmentViewSet)

urlpatterns = [
    path("", include(router.urls)),
    path(
        "create-payment-intent/",
        api_views.create_payment_intent,
        name="create-payment-intent",
    ),
    path("sync/", api_views.sync_actions, name="sync-actions"),
]
