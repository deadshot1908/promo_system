from django.urls import path
from .views import *

urlpatterns = [
    path('campaigns/', CreateCampaignView.as_view()),
    path('coupons/generate/', GenerateCouponView.as_view()),
    path('coupons/', CouponListView.as_view()),
    path('coupons/validate/', ValidateCouponView.as_view()),
    path('coupons/redeem/', RedeemCouponView.as_view()),
]