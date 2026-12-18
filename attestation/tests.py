from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from django.db import IntegrityError,transaction
from .models import Student,Subject,Assessment,Grade
class DomainTests(TestCase):
 def setUp(self):
  self.student=Student.objects.create(full_name='Иванов Иван',group_name='4ИСП-1')
  self.subject=Subject.objects.create(name='Программирование')
  self.assessment=Assessment.objects.create(subject=self.subject,month=10,year=2026)
 def test_grade_range_validation(self):
  from django.core.exceptions import ValidationError
  with self.assertRaises(ValidationError): Grade(assessment=self.assessment,student=self.student,value=6).full_clean()
 def test_assessment_is_unique_per_month(self):
  with self.assertRaises(IntegrityError):
   with transaction.atomic(): Assessment.objects.create(subject=self.subject,month=10,year=2026)
 def test_grade_unique_for_student_assessment(self):
  Grade.objects.create(assessment=self.assessment,student=self.student,value=4)
  with self.assertRaises(IntegrityError):
   with transaction.atomic(): Grade.objects.create(assessment=self.assessment,student=self.student,value=5)
class AccessTests(TestCase):
 def test_dashboard_redirects_to_login(self): self.assertEqual(self.client.get(reverse('dashboard')).status_code,302)
 def test_authenticated_dashboard(self):
  User.objects.create_user(username='teacher',password='pass12345')
  self.client.login(username='teacher',password='pass12345')
  self.assertEqual(self.client.get(reverse('dashboard')).status_code,200)
