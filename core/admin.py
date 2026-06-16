from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Student, Instructor, Employee, Category, Tag, Course, Enrollment, Lesson, Assignment, Submission, Review

class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Role Management', {'fields': ('role',)}),
    )

# Registering your custom role-based user model
admin.site.register(User, CustomUserAdmin)

# Registering profiles and learning resources
admin.site.register(Student)
admin.site.register(Instructor)
admin.site.register(Employee)
admin.site.register(Category)
admin.site.register(Tag)
admin.site.register(Course)
admin.site.register(Enrollment)
admin.site.register(Lesson)

# Registering your final exam bonus feature sets
admin.site.register(Assignment)
admin.site.register(Submission)
admin.site.register(Review)