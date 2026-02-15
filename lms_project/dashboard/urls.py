from django.urls import path
from .views import dashboard_view, update_progress

urlpatterns = [
    path('dashboard/', dashboard_view, name='dashboard'),
    path('progress/<int:enrollment_id>/', update_progress, name='update_progress'),
]
