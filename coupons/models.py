from django.db import models

# Create your models here.

class Campaign(models.Model):
    DISCOUNT_TYPE = (
        ('flat', 'Flat'),
        ('percentage', 'Percentage')
    )

    name = models.CharField(max_length=200)
    prefix = models.CharField(max_length=10)
    discount_type = models.CharField(max_length=20, choices=DISCOUNT_TYPE)
    discount_value = models.DecimalField(max_digits=8, decimal_places=2)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Coupon(models.Model):
    campaign = models.ForeignKey(Campaign, on_delete=models.CASCADE)
    code = models.CharField(max_length=50, unique=True)
    is_used = models.BooleanField(default=False)
    used_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.code