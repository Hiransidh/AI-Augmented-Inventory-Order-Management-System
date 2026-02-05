from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend

from .models import SalesHistory
from .serializers import SalesHistorySerializer
from accounts.permissions import IsManager


class SalesHistoryListView(generics.ListAPIView):
    serializer_class = SalesHistorySerializer
    permission_classes = [IsAuthenticated, IsManager]
    
    queryset = SalesHistory.objects.select_related('product').all()
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['product_id', 'date']


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from accounts.permissions import IsManager
from .services import forecast_demand


class DemandForecastView(APIView):
    permission_classes = [IsAuthenticated, IsManager]

    def get(self, request, product_id):
        days = int(request.GET.get('days', 7))
        window = int(request.GET.get('window', 7))
        
        result = forecast_demand(
            product_id=product_id,
            days=days,
            window=window
        )
        
        return Response(result)
    

from .services import recommend_reorder


class ReorderRecommendationView(APIView):
    permission_classes = [IsAuthenticated, IsManager]

    def get(self, request, product_id):
        days = int(request.GET.get('days', 7))
        window = int(request.GET.get('window', 7))
        
        result = recommend_reorder(
            product_id=product_id,
            days=days,
            window=window
        )
        
        return Response(result)