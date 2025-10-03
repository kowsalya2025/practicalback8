from django.shortcuts import render
from .models import Teacher  # your Teacher model

def teacher_list(request):
    teachers = Teacher.objects.all()
    return render(request, 'teachers/teacher_list.html', {'teachers': teachers})

def teacher_detail(request, id):
    teacher = Teacher.objects.get(id=id)
    return render(request, 'teachers/teacher_detail.html', {'teacher': teacher})

