# students/views.py
from django.shortcuts import render
from .models import Student  # make sure Student model exists

def student_list(request):
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': students})

def student_detail(request, id):
    student = Student.objects.get(id=id)
    return render(request, 'students/student_detail.html', {'student': student})

def dashboard(request):
    return render(request, 'students/dashboard.html')