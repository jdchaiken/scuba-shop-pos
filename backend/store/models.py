# backend/store/models.py
import datetime
import os
from django.conf import settings
from django.contrib import admin
from django.contrib.auth.models import (
    AbstractBaseUser,
    PermissionsMixin,
    BaseUserManager,
)
from django.db import models
from django.utils import timezone
from django.utils.text import slugify
from django.utils.translation import gettext as _


def content_file_name(instance, filename=None):
    """
    Create unique filename that can easily be found in the media folder
    format: /MEDIA_ROOT/accounts/<emailaddress>-<Filename>
    """
    split_instance = str(instance).split(".")
    user_name = slugify(split_instance[0])  # User name (email)
    document_type = slugify(split_instance[1])  # Document type
    file_str = os.path.join("accounts", user_name, f"{document_type}-{filename}")
    full_path = os.path.join(settings.MEDIA_ROOT, file_str)

    if os.path.exists(full_path):
        os.remove(full_path)
    return file_str


class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("The Email field must be set")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        return self.create_user(email, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(_("E-Mail"), max_length=254, unique=True)
    first_name = models.CharField(_("First Name"), max_length=50)
    last_name = models.CharField(_("Last Name"), max_length=50)

    dob = models.DateField(_("Date of Birth"), blank=True, null=True)
    address = models.CharField(_("Street Address"), max_length=100)
    city = models.CharField(_("City"), max_length=50)
    state = models.CharField(_("State/Province"), max_length=50)
    postal_code = models.CharField(_("Postal Code"), max_length=50)
    country = models.CharField(_("Country"), max_length=50, default="USA")

    emer_name = models.CharField(
        _("Emergency Contact Name"), max_length=75, blank=True, null=True
    )
    emer_phone = models.CharField(
        _("Emergency Contact Phone Number"), max_length=50, blank=True, null=True
    )
    emer_email = models.EmailField(
        _("Emergency Contact Email"), max_length=254, blank=True, null=True
    )

    insurance_number = models.CharField(
        _("DAN #"), max_length=50, blank=True, null=True
    )

    is_staff = models.BooleanField(_("Staff Status"), default=False)
    is_active = models.BooleanField(_("Active"), default=True)
    date_joined = models.DateTimeField(_("Joined On"), default=timezone.now)

    objects = CustomUserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["dob", "address", "city", "state", "postal_code"]

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    @property
    @admin.display(description="Waivers Valid?", boolean=True)
    def waivers_valid(self):
        """Check if all required documents are valid."""
        for doc in self.documents.all():
            if not doc.waiver_valid:
                return False
        return True

    @property
    @admin.display(description="Age")
    def age(self):
        if not self.dob:
            return None
        today = timezone.now().date()
        born = self.dob
        return (
            today.year - born.year - ((today.month, today.day) < (born.month, born.day))
        )


class DocumentType(models.Model):
    name = models.CharField(
        _("Document Type"),
        max_length=50,
    )
    validity = models.PositiveIntegerField(
        _("Number of Days Waiver is valid"), default=365
    )

    def __str__(self):
        return self.name


class Document(models.Model):
    type = models.ForeignKey(
        DocumentType,
        verbose_name=_("Document Type"),
        on_delete=models.CASCADE,
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        verbose_name=_("User"),
        on_delete=models.CASCADE,
        related_name="documents",
    )
    document = models.FileField(
        _("Document"), upload_to=content_file_name, max_length=100
    )
    created = models.DateField(_("Created On"), default=timezone.now)

    def __str__(self):
        return f"{self.user.email}.{self.type.name}"

    @property
    @admin.display(description="Waiver Valid?")
    def waiver_valid(self):
        """Document is valid if it's within type.validity from creation."""
        expiration_date = self.created + datetime.timedelta(days=self.type.validity)
        return expiration_date >= timezone.now().date()


# Existing models (Product, Customer replaced by User, Sale, SaleItem, etc.)


class Product(models.Model):
    name = models.CharField(max_length=100)
    sku = models.CharField(max_length=20, unique=True)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    quantity = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.name} ({self.sku})"


class DailyTrip(models.Model):
    TRIP_TYPE_CHOICES = [
        ("FUN DIVE", "Fun Dive"),
        ("DISCOVERY", "Discover Scuba"),
        ("CERTIFIED TRAINING", "Cert. Training"),
    ]

    name = models.CharField(max_length=100)
    date = models.DateField()
    time = models.TimeField(default=timezone.now)
    location = models.CharField(max_length=100)
    trip_type = models.CharField(max_length=30, choices=TRIP_TYPE_CHOICES)
    max_customers = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return f"{self.name} on {self.date} ({self.trip_type})"


class TripBooking(models.Model):
    user = models.ForeignKey("User", on_delete=models.CASCADE)
    trip = models.ForeignKey("DailyTrip", on_delete=models.CASCADE)
    booked_on = models.DateTimeField(auto_now_add=True)
    paid = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name} booked {self.trip.name}"


class Equipment(models.Model):
    name = models.CharField(max_length=100)
    product = models.ForeignKey(
        "Product", on_delete=models.SET_NULL, null=True, blank=True
    )
    serial_number = models.CharField(max_length=50, unique=True)
    is_rentable = models.BooleanField(default=True)
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.name} ({self.serial_number})"


class EquipmentRental(models.Model):
    user = models.ForeignKey("User", on_delete=models.CASCADE)
    equipment = models.ForeignKey("Equipment", on_delete=models.CASCADE)
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    returned = models.BooleanField(default=False)
    rental_fee = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return (
            f"{self.user.first_name} {self.user.last_name} rents {self.equipment.name}"
        )


class Course(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=8, decimal_places=2)
    start_date = models.DateField()
    end_date = models.DateField()
    instructor = models.CharField(max_length=100)

    def __str__(self):
        return self.title


class CourseEnrollment(models.Model):
    user = models.ForeignKey("User", on_delete=models.CASCADE)
    course = models.ForeignKey("Course", on_delete=models.CASCADE)
    enrolled_on = models.DateTimeField(auto_now_add=True)
    paid = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name} enrolled in {self.course.title}"
