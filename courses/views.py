from django.shortcuts import render
from .models import Course  # Make sure you have a Course model

# List of all courses
def course_list(request):
    courses = Course.objects.all()
    return render(request, 'courses/course_list.html', {'courses': courses})

# Detail of a single course
def course_detail(request, id):
    course = Course.objects.get(id=id)
    return render(request, 'courses/course_detail.html', {'course': course})

