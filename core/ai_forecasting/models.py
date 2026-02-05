from django.db import models
from inventory.models import Product


class SalesHistory(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    date = models.DateField()
    quantity_sold = models.PositiveIntegerField()
    
    def __str__(self):
        return f"{self.product.name} - {self.date} - {self.quantity_sold}"