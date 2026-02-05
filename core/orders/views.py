from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from decimal import Decimal

from .models import Order, OrderItem
from .serializers import OrderSerializer, OrderItemCreateSerializer
from inventory.models import Product, Inventory
from accounts.permissions import IsCustomer

class CreateOrderView(APIView):
    permission_classes = [IsAuthenticated, IsCustomer]

    def post(self, request):
        serializer = OrderItemCreateSerializer(data=request.data, many=True)
        serializer.is_valid(raise_exception=True)
        
        items_data = serializer.validated_data
        total_amount = Decimal('0.00')
        
        order = Order.objects.create(
            customer =request.user,
            total_amount=0
        )
        
        for item in items_data:
            product = Product.objects.get(id=item['product_id'])
            inventory = product.inventory
            
            if inventory.current_stock < item['quantity']:
                return Response(
                    {"error": f"Insufficient stock for product {product.name}."},
                    status=400
                )
            
            inventory.current_stock -= item['quantity']
            inventory.save()
            
            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=item['quantity'],
                price_at_purchase=product.price
            )
            
            total_amount += product.price * item['quantity']
            
        order.total_amount = total_amount
        order.save()
        
        return Response(OrderSerializer(order).data, status=201)
    
    
from rest_framework import generics
from accounts.permissions import IsManager

class MyOrderView(generics.ListAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated, IsCustomer]

    def get_queryset(self):
        return Order.objects.filter(customer=self.request.user)
    
class AllOrdersView(generics.ListAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated, IsManager]
    
    queryset = Order.objects.all()
    
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Order
from inventory.models import Inventory
from accounts.permissions import IsManager, IsCustomer
from ai_forecasting.models import SalesHistory
from django.utils.timezone import now


class UpdateOrderStatusView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, order_id):
        new_status = request.data.get('status')

        if new_status not in ['CONFIRMED', 'CANCELLED']:
            return Response(
                {"error": "Invalid status"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            order = Order.objects.select_related('customer').prefetch_related('items__product__inventory').get(id=order_id)
        except Order.DoesNotExist:
            return Response({"error": "Order not found"}, status=404)

        # Authorization rules
        if new_status == 'CONFIRMED':
            if not IsManager().has_permission(request, self):
                return Response({"error": "Only admin/manager can confirm orders"}, status=403)
            
            if order.status == 'CONFIRMED':
                return Response(
                    {"message": "Order already confirmed"},
                    status=200
                )
                
            today = now().date()
            for item in order.items.all():
                SalesHistory.objects.create(
                    product=item.product,
                    date = today,
                    quantity_sold=item.quantity
                )
                
            order.status = 'CONFIRMED'
            order.save()
            
            return Response(
                {"message": "Order confirmed successfully"},
                status=200
            )

        if new_status == 'CANCELLED':
            # Customer can cancel only own pending order
            if order.status != 'PENDING':
                return Response({"error": "Only pending orders can be cancelled"}, status=400)

            if request.user.role == 'CUSTOMER' and order.customer != request.user:
                return Response({"error": "You can cancel only your own orders"}, status=403)

        # If already in target status, no-op
        if order.status == new_status:
            return Response({"message": "Order already in this status"}, status=200)

        # Restore stock on cancel
        if new_status == 'CANCELLED':
            for item in order.items.all():
                inventory = item.product.inventory
                inventory.current_stock += item.quantity
                inventory.save()

        order.status = new_status
        order.save()

        return Response(
            {"message": f"Order {new_status.lower()} successfully"},
            status=200
        )
