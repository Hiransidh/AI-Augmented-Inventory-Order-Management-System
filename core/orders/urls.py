from django.urls import path
from .views import CreateOrderView, MyOrderView, AllOrdersView, UpdateOrderStatusView

urlpatterns = [
    path('create/', CreateOrderView.as_view()),
    path('my/', MyOrderView.as_view()),
    path('all/', AllOrdersView.as_view()),
    path('<int:order_id>/status/', UpdateOrderStatusView.as_view()),
]