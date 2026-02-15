from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Review
from .forms import ReviewForm
from dashboard.models import Enrollment

@login_required
def add_review(request, course_id):
    enrollment = Enrollment.objects.filter(
        student=request.user,
        course_id=course_id,
        completed=True
    ).first()

    if not enrollment:
        return redirect('dashboard')

    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.student = request.user
            review.course_id = course_id
            review.save()
            return redirect('dashboard')
    else:
        form = ReviewForm()

    return render(request, 'reviews/add_review.html', {'form': form})
