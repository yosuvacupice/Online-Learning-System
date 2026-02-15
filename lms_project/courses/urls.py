from django.urls import path
from .views import course_list, enroll_course, view_lecture, course_detail, complete_lecture

urlpatterns = [
    path('courses/', course_list, name='course_list'),
    path('enroll/<int:course_id>/', enroll_course, name='enroll_course'),
    path('lecture/<int:lecture_id>/', view_lecture, name='view_lecture'),
    path('course/<int:course_id>/', course_detail, name='course_detail'),
    path('complete-lecture/<int:lecture_id>/', complete_lecture, name='complete_lecture'),
]
