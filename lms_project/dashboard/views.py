from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def dashboard_view(request):
    return render(request, 'dashboard/dashboard.html')

from .models import Enrollment
from django.contrib.auth.decorators import login_required

@login_required
def dashboard_view(request):
    enrollments = Enrollment.objects.filter(student=request.user)
    return render(request, 'dashboard/dashboard.html', {'enrollments': enrollments})

from django.shortcuts import get_object_or_404, redirect

@login_required
def update_progress(request, enrollment_id):
    enrollment = get_object_or_404(Enrollment, id=enrollment_id, student=request.user)

    if enrollment.progress < 100:
        enrollment.progress += 20   # increase 20% each click
        if enrollment.progress >= 100:
            enrollment.progress = 100
            enrollment.completed = True
        enrollment.save()

    return redirect('dashboard')
