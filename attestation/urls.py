from django.urls import path
from django.contrib.auth import views as auth
from . import views
urlpatterns=[path('login/',auth.LoginView.as_view(template_name='attestation/login.html'),name='login'),path('logout/',auth.LogoutView.as_view(),name='logout'),path('',views.dashboard,name='dashboard'),path('students/',views.students,name='students'),path('subjects/',views.subjects,name='subjects'),path('assessments/',views.assessments,name='assessments'),path('grades/',views.grades,name='grades'),path('grades/<int:pk>/delete/',views.delete_grade,name='delete_grade')]
