from django.contrib import admin
from .models import Course, Teacher, Student

# Register your models here.
@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('teacher_name', 'teacher_email', 'teacher_phone', 'subject', 'years_of_experience')
    search_fields = ('teacher_name', 'teacher_email', 'subject')
    list_filter = ('subject', 'years_of_experience')


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('student_name', 'student_email', 'student_phone', 'course_enrolled')
    search_fields = ('student_name', 'student_email', 'course_enrolled')
    list_filter = ('course_enrolled',)

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('course_name', 'course_duration', 'course_start_date', 'course_end_date')
    search_fields = ('course_name',)
    list_filter = ('course_duration', 'course_start_date', 'course_end_date')    