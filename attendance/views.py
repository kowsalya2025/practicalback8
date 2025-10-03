from django.shortcuts import render, redirect
from students.models import Student
from .models import Attendance

def mark_attendance(request):
    students = Student.objects.all()
    if request.method == 'POST':
        for student in students:
            status = request.POST.get(f'status_{student.id}')
            Attendance.objects.create(student=student, status=status)
        return redirect('monthly_attendance')
    return render(request, 'attendance/mark_attendance.html', {'students': students})

def monthly_attendance(request):
    students = Student.objects.all()
    records = []
    for student in students:
        total_days = Attendance.objects.filter(student=student).count()
        present_days = Attendance.objects.filter(student=student, status='Present').count()
        records.append({
            'student': student,
            'total_days': total_days,
            'present': present_days,
            'percent': (present_days / total_days * 100) if total_days else 0
        })
    return render(request, 'attendance/monthly_attendance.html', {'records': records})

