# backend/store/api_views.py
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from .serializers import (
    TripBookingSerializer,
    EquipmentRentalSerializer,
    CourseEnrollmentSerializer,
)
import stripe
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator

stripe.api_key = settings.STRIPE_SECRET_KEY


@api_view(["POST"])
@permission_classes([AllowAny])
@method_decorator(csrf_exempt, name="dispatch")
def create_payment_intent(request):
    try:
        amount = request.data.get("amount")
        if not amount:
            return Response(
                {"error": "Amount is required"}, status=status.HTTP_400_BAD_REQUEST
            )

        intent = stripe.PaymentIntent.create(
            amount=int(float(amount) * 100),  # Convert to cents
            currency="usd",
            payment_method_types=["card"],
        )
        return Response({"clientSecret": intent.client_secret})
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(["POST"])
def sync_actions(request):
    responses = []
    for action in request.data:
        if action["type"] == "trip-booking":
            serializer = TripBookingSerializer(data=action["payload"])
        elif action["type"] == "equipment-rental":
            serializer = EquipmentRentalSerializer(data=action["payload"])
        elif action["type"] == "course-enrollment":
            serializer = CourseEnrollmentSerializer(data=action["payload"])
        else:
            continue  # Unknown action type

        if serializer.is_valid():
            serializer.save()
            responses.append(serializer.data)
        else:
            responses.append(serializer.errors)
    return Response(responses, status=status.HTTP_200_OK)
