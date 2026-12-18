from django import forms
from .models import Student,Subject,Assessment,Grade
class StudentForm(forms.ModelForm):
 class Meta: model=Student; fields=['full_name','group_name','email','is_active']
class SubjectForm(forms.ModelForm):
 class Meta: model=Subject; fields=['name','teacher']
class AssessmentForm(forms.ModelForm):
 class Meta: model=Assessment; fields=['subject','month','year','description']
class GradeForm(forms.ModelForm):
 class Meta: model=Grade; fields=['assessment','student','value','comment']
