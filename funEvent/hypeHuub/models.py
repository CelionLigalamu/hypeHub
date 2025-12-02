from django.db import models

# Create your models here.
class event(models.Model):
    name = models.CharField(max_length=200)
    image = models.CharField(max_length=255)
    description = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    price_regular = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    price_vip = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    price_vvip = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateField(auto_now_add=True) 
    updated_at = models.DateField(auto_now=True)
    
    def __str__(self):
        return self.name

