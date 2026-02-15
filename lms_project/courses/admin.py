from django.contrib import admin
from .models import Course, Module, Lecture

admin.site.register(Course)
admin.site.register(Module)
admin.site.register(Lecture)
