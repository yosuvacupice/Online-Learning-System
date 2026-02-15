from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse

from .models import Course, Module, Lecture
from dashboard.models import Enrollment, LectureProgress


# ---------------------------
# Course List
# ---------------------------
def course_list(request):
    courses = Course.objects.all()
    return render(request, 'courses/course_list.html', {'courses': courses})


# ---------------------------
# Enroll Course
# ---------------------------
@login_required
def enroll_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    Enrollment.objects.get_or_create(
        student=request.user,
        course=course
    )

    return redirect('dashboard')


# ---------------------------
# Course Detail (Modules + Lectures)
# ---------------------------
@login_required
def course_detail(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    modules = Module.objects.filter(course=course).prefetch_related('lecture_set')

    completed_lectures = LectureProgress.objects.filter(
        student=request.user,
        lecture__module__course=course,
        completed=True
    ).values_list('lecture_id', flat=True)

    return render(request, 'courses/course_detail.html', {
        'course': course,
        'modules': modules,
        'completed_lectures': completed_lectures
    })


# ---------------------------
# View Lecture (ONLY render page)
# ---------------------------
@login_required
def view_lecture(request, lecture_id):
    lecture = get_object_or_404(Lecture, id=lecture_id)

    enrollment = Enrollment.objects.filter(
        student=request.user,
        course=lecture.module.course
    ).first()

    if not enrollment:
        return redirect('course_list')

    return render(request, 'courses/lecture_view.html', {'lecture': lecture})


# ---------------------------
# Complete Lecture (AJAX)
# ---------------------------
@login_required
def complete_lecture(request, lecture_id):
    lecture = get_object_or_404(Lecture, id=lecture_id)

    progress_obj, created = LectureProgress.objects.get_or_create(
        student=request.user,
        lecture=lecture
    )

    if not progress_obj.completed:
        progress_obj.completed = True
        progress_obj.save()

        enrollment = Enrollment.objects.get(
            student=request.user,
            course=lecture.module.course
        )

        total = Lecture.objects.filter(
            module__course=lecture.module.course
        ).count()

        completed = LectureProgress.objects.filter(
            student=request.user,
            lecture__module__course=lecture.module.course,
            completed=True
        ).count()

        percentage = int((completed / total) * 100)

        enrollment.progress = percentage

        if percentage == 100:
            enrollment.completed = True

        enrollment.save()

    return JsonResponse({"status": "success"})