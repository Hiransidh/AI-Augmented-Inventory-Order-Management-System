from datetime import timedelta
from django.utils.timezone import now
from django.db.models import Sum

from .models import SalesHistory

def forecast_demand(product_id, days=7, window=7):
    """
    Simple moving average forecast.
    - window: how many past days to average
    - days: how many future days to predict
    """
    
    end_date = now().date()
    start_date = end_date - timedelta(days=window)
    
    sales = SalesHistory.objects.filter(
        product_id=product_id,
        date__gte=start_date,
        date__lte=end_date
        ).aggregate(total=Sum('quantity_sold'))
    
    total_sold = sales['total'] or 0
    avg_daily_demand = total_sold / window
    
    predicted_demand = round(avg_daily_demand * days)
    
    return {
        'product_id': product_id,
        'window_days': window,
        'forecast_days': days,
        'avg_daily_demand': round(avg_daily_demand, 2),
        'predicted_demand': predicted_demand
    }
    

from inventory.models import Product

def recommend_reorder(product_id, days = 7, window=7):
    forecast = forecast_demand(product_id, days=days, window=window)
    
    product = Product.objects.select_related('inventory').get(id=product_id)
    inventory = product.inventory
    
    required_stock = forecast['predicted_demand'] + inventory.reorder_level
    current_stock = inventory.current_stock
    
    if current_stock < required_stock:
        return {
            'product_id': product_id,
            'current_stock': current_stock,
            'required_stock': required_stock,
            'reorder_quantity': required_stock - current_stock,
            'action': 'REORDER'
        }
        
    return {
        'product_id': product_id,
        'current_stock': current_stock,
        'required_stock': required_stock,
        'reorder_quantity': 0,
        'action': 'OK'
    }
        