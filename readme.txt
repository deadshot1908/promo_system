Setup :

1. Clone the GitHub repo in your local system.
2. Install the requirements.txt 
3. Your project is ready to run

Endpoints :

1. POST /api/campaigns/ : Creates a new promo campaign. 
2. POST /api/coupons/generate/ : Creates a unique coupon code for a valid campaign. 
3. GET /api/coupons/ : Returns coupons
4. POST /api/coupons/validate/ : Checks whether a coupon exists, is unused, and belongs to an active campaign. 
5. POST /api/coupons/redeem/ : Marks a valid coupon as used and sets used_at. 


Sample API :

1. api/campaign/

Body :

{
  "name": "Holi Sale",
  "prefix": "HOLI",
  "discount_type": "flat",
  "discount_value": 100,
  "is_active": true
}

Response :

{
    "message": "Campaign created successfully",
    "data": {
        "id": 3,
        "name": "Holi Sale",
        "prefix": "HOLI",
        "discount_type": "flat",
        "discount_value": "100.00",
        "is_active": true,
        "created_at": "2026-03-15T09:37:34.567710Z"
    }
}



2. api/coupons/generate/

Body : 

{
  "campaign_id": 2
}

Response:

{
    "message": "Coupon generated successfully",
    "coupon_code": "HOLI-50054F"
}


3. api/coupons

Response:

[
    {
        "id": 6,
        "code": "HOLI-12A7AF",
        "is_used": false,
        "used_at": null,
        "created_at": "2026-03-15T09:40:17.636813Z",
        "campaign": 3
    },
    {
        "id": 5,
        "code": "HOLI-50054F",
        "is_used": false,
        "used_at": null,
        "created_at": "2026-03-15T09:40:03.805070Z",
        "campaign": 3
    }
]


4. api/coupons/validate/

Body :

{
  "code": "HOLI-50054F"
}


Response :

{
    "message": "Coupon is valid",
    "campaign": "Holi Sale",
    "discount_type": "flat",
    "discount_value": 100.0
}


5. api/coupons/redeem

Body :

{
  "code": "HOLI-50054F"
}

Response :

{
    "message": "Coupon redeemed successfully"
}



Improvement :

1. I will like to improve the coupon fetching logic like searching with particular campaign 
