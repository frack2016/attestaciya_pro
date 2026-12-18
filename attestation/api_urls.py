from rest_framework.routers import DefaultRouter
from .api import StudentViewSet,SubjectViewSet,AssessmentViewSet,GradeViewSet
router=DefaultRouter()
router.register('students',StudentViewSet); router.register('subjects',SubjectViewSet); router.register('assessments',AssessmentViewSet); router.register('grades',GradeViewSet)
urlpatterns=router.urls
