from rest_framework import serializers
from .models import Inventory, Product

class InventorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Inventory
        fields = ['current_stock', 'reorder_level']
        

class ProductSerializer(serializers.ModelSerializer):
    inventory = InventorySerializer(read_only=True)
    inventory_data = InventorySerializer(write_only=True)

    class Meta:
        model = Product
        fields = [
            'id',
            'name',
            'sku',
            'price',
            'description',
            'inventory',
            'inventory_data'
        ]

    def create(self, validated_data):
        inventory_data = validated_data.pop('inventory_data')

        product = Product.objects.create(**validated_data)

        Inventory.objects.create(
            product=product,
            current_stock=inventory_data['current_stock'],
            reorder_level=inventory_data['reorder_level']
        )

        return product

