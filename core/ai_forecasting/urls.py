from django.urls import path
from .views import SalesHistoryListView, DemandForecastView, ReorderRecommendationView

urlpatterns = [
    path('sales-history/', SalesHistoryListView.as_view()),
    path('forecast/<int:product_id>/', DemandForecastView.as_view()),
    path('reorder/<int:product_id>/', ReorderRecommendationView.as_view()),
]
