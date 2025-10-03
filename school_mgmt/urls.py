from django.contrib import admin
from django.urls import path  # <--- This is required
from students import views as student_views
from teachers import views as teacher_views
from courses import views as course_views
from exams import views as exam_views
from attendance import views as attendance_views
from marks import views as marks_views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Dashboard
    path('', student_views.dashboard, name='dashboard'),

    # Students
    path('students/', student_views.student_list, name='student_list'),
    path('students/<int:id>/', student_views.student_detail, name='student_detail'),

    # Teachers
    path('teachers/', teacher_views.teacher_list, name='teacher_list'),
    path('teachers/<int:id>/', teacher_views.teacher_detail, name='teacher_detail'),

    # Courses
    path('courses/', course_views.course_list, name='course_list'),
    path('courses/<int:id>/', course_views.course_detail, name='course_detail'),

    # Exams
    path('exams/', exam_views.exam_list, name='exam_list'),
    path('exams/<int:id>/', exam_views.exam_detail, name='exam_detail'),

    # Attendance
    path('attendance/mark/', attendance_views.mark_attendance, name='mark_attendance'),
    path('attendance/monthly/', attendance_views.monthly_attendance, name='monthly_attendance'),

    # Marks
    path('marks/add/', marks_views.add_marks, name='add_marks'),
    path('marks/view/', marks_views.view_marks, name='view_marks'),
]




