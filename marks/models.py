from django.db import models
from students.models import Student
from exams.models import Exam

class Marks(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE)
    marks_obtained = models.IntegerField()
    max_marks = models.IntegerField(default=100)

    def __str__(self):
        return f"{self.student.name} - {self.exam.name}"



