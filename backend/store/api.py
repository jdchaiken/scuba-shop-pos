# backend/store/api.py
from rest_framework import viewsets
from .models import (
    User,
    Document,
    DocumentType,
    Product,
    DailyTrip,
    TripBooking,
    Equipment,
    EquipmentRental,
    Course,
    CourseEnrollment,
)
from .serializers import (
    UserSerializer,
    DocumentSerializer,
    DocumentTypeSerializer,
    ProductSerializer,
    DailyTripSerializer,
    TripBookingSerializer,
    EquipmentSerializer,
    EquipmentRentalSerializer,
    CourseSerializer,
    CourseEnrollmentSerializer,
)
from .permissions import IsStaffOrReadOnly
from rest_framework.permissions import IsAuthenticated


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated, IsStaffOrReadOnly]


class DocumentTypeViewSet(viewsets.ModelViewSet):
    queryset = DocumentType.objects.all()
    serializer_class = DocumentTypeSerializer
    permission_classes = [IsAuthenticated, IsStaffOrReadOnly]


class DocumentViewSet(viewsets.ModelViewSet):
    queryset = Document.objects.all()
    serializer_class = DocumentSerializer
    permission_classes = [IsAuthenticated]


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated, IsStaffOrReadOnly]


class DailyTripViewSet(viewsets.ModelViewSet):
    queryset = DailyTrip.objects.all()
    serializer_class = DailyTripSerializer
    permission_classes = [IsAuthenticated, IsStaffOrReadOnly]


class TripBookingViewSet(viewsets.ModelViewSet):
    queryset = TripBooking.objects.all()
    serializer_class = TripBookingSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class EquipmentViewSet(viewsets.ModelViewSet):
    queryset = Equipment.objects.all()
    serializer_class = EquipmentSerializer
    permission_classes = [IsAuthenticated, IsStaffOrReadOnly]


class EquipmentRentalViewSet(viewsets.ModelViewSet):
    queryset = EquipmentRental.objects.all()
    serializer_class = EquipmentRentalSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [IsAuthenticated, IsStaffOrReadOnly]


class CourseEnrollmentViewSet(viewsets.ModelViewSet):
    queryset = CourseEnrollment.objects.all()
    serializer_class = CourseEnrollmentSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
