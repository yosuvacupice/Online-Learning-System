from django.urls import path
from .views import add_review

urlpatterns = [
    path('review/<int:course_id>/', add_review, name='add_review'),
]
