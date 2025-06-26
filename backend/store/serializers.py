# backend/store/serializers.py
from rest_framework import serializers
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
from django.contrib.auth import get_user_model


class DocumentTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = DocumentType
        fields = "__all__"


class DocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Document
        fields = "__all__"


class UserSerializer(serializers.ModelSerializer):
    documents = DocumentSerializer(many=True, read_only=True)
    age = serializers.IntegerField(read_only=True)
    waivers_valid = serializers.BooleanField(read_only=True)

    class Meta:
        model = User
        fields = "__all__"


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = "__all__"


class DailyTripSerializer(serializers.ModelSerializer):
    class Meta:
        model = DailyTrip
        fields = "__all__"


class TripBookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = TripBooking
        fields = "__all__"


class EquipmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Equipment
        fields = "__all__"


class EquipmentRentalSerializer(serializers.ModelSerializer):
    class Meta:
        model = EquipmentRental
        fields = "__all__"


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = "__all__"


class CourseEnrollmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = CourseEnrollment
        fields = "__all__"
