from rest_framework import viewsets
from .models import Student,Subject,Assessment,Grade
from .serializers import StudentSerializer,SubjectSerializer,AssessmentSerializer,GradeSerializer
class StudentViewSet(viewsets.ModelViewSet):
 queryset=Student.objects.all(); serializer_class=StudentSerializer
class SubjectViewSet(viewsets.ModelViewSet):
 queryset=Subject.objects.all(); serializer_class=SubjectSerializer
class AssessmentViewSet(viewsets.ModelViewSet):
 queryset=Assessment.objects.select_related('subject').all(); serializer_class=AssessmentSerializer
class GradeViewSet(viewsets.ModelViewSet):
 queryset=Grade.objects.select_related('student','assessment').all(); serializer_class=GradeSerializer
