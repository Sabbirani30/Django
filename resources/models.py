from django.db import models
from django.contrib.auth.models import User
# Create your models here.
#One to One relationship with User model
class Teacher(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    teacher_name = models.CharField(max_length=100)
    teacher_email = models.EmailField()
    teacher_phone = models.CharField(max_length=15)
    teacher_address = models.TextField()
    teacher_registration_number = models.CharField(max_length=50)
    subject = models.CharField(max_length=100)
    years_of_experience = models.IntegerField()

#Many to One relationship with User model
class Student(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    student_name = models.CharField(max_length=100)
    student_email = models.EmailField()
    student_phone = models.CharField(max_length=15)
    student_address = models.TextField()
    student_registration_number = models.CharField(max_length=50)
    course_enrolled = models.CharField(max_length=100)    

#Many to Many relationship with User model
class Course(models.Model):
    user = models.ManyToManyField(User)
    course_name = models.CharField(max_length=100)
    course_description = models.TextField()
    course_duration = models.IntegerField()  # Duration in weeks
    course_start_date = models.DateField()
    course_end_date = models.DateField()

    def course_teacher(self):
        return ", ".join([teacher.teacher_name for teacher in self.teacher_set.all()])    

