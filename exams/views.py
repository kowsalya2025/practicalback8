from django.shortcuts import render
from .models import Exam  # Make sure you have an Exam model

# List of all exams
def exam_list(request):
    exams = Exam.objects.all()
    return render(request, 'exams/exam_list.html', {'exams': exams})

# Detail of a single exam
def exam_detail(request, id):
    exam = Exam.objects.get(id=id)
    return render(request, 'exams/exam_detail.html', {'exam': exam})

