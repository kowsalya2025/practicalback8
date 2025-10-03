from django.shortcuts import render, redirect
from students.models import Student
from exams.models import Exam
from .models import Marks

from django.shortcuts import render, redirect
from .models import Marks
from students.models import Student
from exams.models import Exam

def add_marks(request):
    if request.method == "POST":
        student_id = request.POST.get("student")
        exam_id = request.POST.get("exam")
        marks_obtained = request.POST.get("marks_obtained")
        max_marks = request.POST.get("max_marks")

        student = Student.objects.get(id=student_id)
        exam = Exam.objects.get(id=exam_id)

        Marks.objects.create(
            student=student,
            exam=exam,
            marks_obtained=marks_obtained,
            max_marks=max_marks
        )
        return redirect("view_marks")

    students = Student.objects.all()
    exams = Exam.objects.all()
    return render(request, "marks/add_marks.html", {"students": students, "exams": exams})


def view_marks(request):
    all_marks = Marks.objects.all()
    return render(request, 'marks/view_marks.html', {'marks': all_marks})

