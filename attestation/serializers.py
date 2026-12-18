from rest_framework import serializers
from .models import Student,Subject,Assessment,Grade
class StudentSerializer(serializers.ModelSerializer):
 class Meta: model=Student; fields='__all__'
class SubjectSerializer(serializers.ModelSerializer):
 class Meta: model=Subject; fields='__all__'
class AssessmentSerializer(serializers.ModelSerializer):
 subject_name=serializers.CharField(source='subject.name',read_only=True)
 class Meta: model=Assessment; fields='__all__'
class GradeSerializer(serializers.ModelSerializer):
 student_name=serializers.CharField(source='student.full_name',read_only=True)
 class Meta: model=Grade; fields='__all__'
