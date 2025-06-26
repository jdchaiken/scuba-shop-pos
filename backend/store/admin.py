# backend/store/admin.py
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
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


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    model = User
    list_display = (
        "email",
        "first_name",
        "last_name",
        "is_staff",
        "waivers_valid",
        "age",
    )
    list_filter = ("is_staff", "is_active")
    ordering = ("email",)
    search_fields = ("email", "first_name", "last_name")
    fieldsets = (
        (None, {"fields": ("email", "password")}),
        (
            "Personal Info",
            {
                "fields": (
                    "first_name",
                    "last_name",
                    "dob",
                    "address",
                    "city",
                    "state",
                    "postal_code",
                    "country",
                )
            },
        ),
        (
            "Emergency Contact",
            {
                "fields": ("emer_name", "emer_phone", "emer_email"),
            },
        ),
        ("Insurance", {"fields": ("insurance_number",)}),
        (
            "Permissions",
            {
                "fields": (
                    "is_staff",
                    "is_active",
                    "is_superuser",
                    "groups",
                    "user_permissions",
                )
            },
        ),
        ("Important Dates", {"fields": ("last_login", "date_joined")}),
    )
    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": ("email", "password1", "password2"),
            },
        ),
    )


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ("user", "type", "created", "waiver_valid")
    list_filter = ("type", "created")


@admin.register(DocumentType)
class DocumentTypeAdmin(admin.ModelAdmin):
    list_display = ("name", "validity")


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "sku", "price", "quantity")
    search_fields = ("name", "sku")


@admin.register(DailyTrip)
class DailyTripAdmin(admin.ModelAdmin):
    list_display = ("name", "date", "trip_type", "max_customers", "price")
    list_filter = ("trip_type", "date")


@admin.register(TripBooking)
class TripBookingAdmin(admin.ModelAdmin):
    list_display = ("user", "trip", "booked_on", "paid")
    list_filter = ("paid", "booked_on")


@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = ("name", "serial_number", "is_rentable", "notes")
    list_filter = ("is_rentable",)


@admin.register(EquipmentRental)
class EquipmentRentalAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "equipment",
        "start_date",
        "end_date",
        "returned",
        "rental_fee",
    )
    list_filter = ("returned", "start_date")


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("title", "start_date", "end_date", "instructor", "price")
    list_filter = ("start_date", "end_date", "instructor")


@admin.register(CourseEnrollment)
class CourseEnrollmentAdmin(admin.ModelAdmin):
    list_display = ("user", "course", "enrolled_on", "paid")
    list_filter = ("paid", "enrolled_on")
