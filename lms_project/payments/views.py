from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from courses.models import Course
from .models import Payment
from dashboard.models import Enrollment
import uuid


@login_required
def initiate_payment(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    # Check already paid
    existing_payment = Payment.objects.filter(
        student=request.user,
        course=course,
        status="Success"
    ).first()

    if existing_payment:
        return redirect('dashboard')

    if request.method == "POST":
        payment = Payment.objects.create(
            student=request.user,
            course=course,
            transaction_id=str(uuid.uuid4()),
            status="Success"
        )

        Enrollment.objects.get_or_create(
            student=request.user,
            course=course
        )

        return render(request, "payments/payment_success.html", {"payment": payment})

    return render(request, "payments/payment_page.html", {"course": course})
