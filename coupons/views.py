from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, generics
from django.utils import timezone
from django.db import transaction
import uuid

from .models import Campaign, Coupon
from .serializers import CampaignSerializer, CouponSerializer


# -------------------------------
# Create Campaign API
# POST /api/campaigns/
# -------------------------------
class CreateCampaignView(APIView):

    def post(self, request):
        serializer = CampaignSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "Campaign created successfully", "data": serializer.data},
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# -------------------------------
# Generate Coupon API
# POST /api/coupons/generate/
# -------------------------------
class GenerateCouponView(APIView):

    def post(self, request):

        campaign_id = request.data.get("campaign_id")

        if not campaign_id:
            return Response(
                {"error": "campaign_id is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            campaign = Campaign.objects.get(id=campaign_id)

            # Generate unique coupon code
            unique_part = uuid.uuid4().hex[:6].upper()
            coupon_code = f"{campaign.prefix}-{unique_part}"

            coupon = Coupon.objects.create(
                campaign=campaign,
                code=coupon_code
            )

            return Response(
                {
                    "message": "Coupon generated successfully",
                    "coupon_code": coupon.code
                },
                status=status.HTTP_201_CREATED
            )

        except Campaign.DoesNotExist:
            return Response(
                {"error": "Campaign not found"},
                status=status.HTTP_404_NOT_FOUND
            )


# -------------------------------
# List Coupons API
# GET /api/coupons/
# -------------------------------
class CouponListView(generics.ListAPIView):

    def get(self, request):
        coupons = Coupon.objects.all()
        serializer = CouponSerializer(coupons, many=True)
        return Response(serializer.data)


# -------------------------------
# Validate Coupon API
# POST /api/coupons/validate/
# -------------------------------
class ValidateCouponView(APIView):

    def post(self, request):

        code = request.data.get("code")

        if not code:
            return Response(
                {"error": "Coupon code is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            coupon = Coupon.objects.get(code=code)

            if coupon.is_used:
                return Response(
                    {"message": "Coupon already used"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            if not coupon.campaign.is_active:
                return Response(
                    {"message": "Campaign is inactive"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            return Response(
                {
                    "message": "Coupon is valid",
                    "campaign": coupon.campaign.name,
                    "discount_type": coupon.campaign.discount_type,
                    "discount_value": coupon.campaign.discount_value
                },
                status=status.HTTP_200_OK
            )

        except Coupon.DoesNotExist:
            return Response(
                {"message": "Invalid coupon"},
                status=status.HTTP_404_NOT_FOUND
            )


# -------------------------------
# Redeem Coupon API
# POST /api/coupons/redeem/
# -------------------------------
class RedeemCouponView(APIView):

    def post(self, request):

        code = request.data.get("code")

        if not code:
            return Response(
                {"error": "Coupon code is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            # Prevent duplicate redemption using transaction lock
            with transaction.atomic():
                coupon = Coupon.objects.select_for_update().get(code=code)

                if coupon.is_used:
                    return Response(
                        {"message": "Coupon already redeemed"},
                        status=status.HTTP_400_BAD_REQUEST
                    )

                if not coupon.campaign.is_active:
                    return Response(
                        {"message": "Campaign is inactive"},
                        status=status.HTTP_400_BAD_REQUEST
                    )

                coupon.is_used = True
                coupon.used_at = timezone.now()
                coupon.save()

                return Response(
                    {"message": "Coupon redeemed successfully"},
                    status=status.HTTP_200_OK
                )

        except Coupon.DoesNotExist:
            return Response(
                {"message": "Invalid coupon"},
                status=status.HTTP_404_NOT_FOUND
            )