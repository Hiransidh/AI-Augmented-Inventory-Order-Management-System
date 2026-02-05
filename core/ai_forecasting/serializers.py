from rest_framework import serializers
from .models import SalesHistory


class SalesHistorySerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    
    class Meta:
        model = SalesHistory
        fields = ['id', 'product_id', 'product_name', 'date', 'quantity_sold']
        
        