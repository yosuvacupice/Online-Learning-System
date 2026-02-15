from django.urls import path
from .views import initiate_payment

urlpatterns = [
    path('pay/<int:course_id>/', initiate_payment, name='initiate_payment'),
]
