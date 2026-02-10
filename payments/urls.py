from django.urls import path
from .views import (
    record_payment,
    update_payment_status,
    fetch_payments_for_order,
    refund_payment,
)

urlpatterns = [
    path('payments/', record_payment),
    path('payments/<int:payment_id>/status/', update_payment_status),
    path('orders/<str:order_id>/payments/', fetch_payments_for_order),
    path('payments/<int:payment_id>/refund/', refund_payment),
]
