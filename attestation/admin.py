from django.contrib import admin
from .models import Student,Subject,Assessment,Grade
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
 list_display=('full_name','group_name','email','is_active'); search_fields=('full_name','group_name'); list_filter=('group_name','is_active')
@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin): list_display=('name','teacher')
class GradeInline(admin.TabularInline): model=Grade; extra=0
@admin.register(Assessment)
class AssessmentAdmin(admin.ModelAdmin): list_display=('subject','month','year'); inlines=[GradeInline]
@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin): list_display=('student','assessment','value')
