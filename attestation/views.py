from django.contrib.auth.decorators import login_required
from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import messages
from django.db.models import Avg
from .models import Student,Subject,Assessment,Grade
from .forms import StudentForm,SubjectForm,AssessmentForm,GradeForm
@login_required
def dashboard(request):
 return render(request,'attestation/dashboard.html',{'students':Student.objects.filter(is_active=True).count(),'subjects':Subject.objects.count(),'assessments':Assessment.objects.count(),'grades':Grade.objects.count(),'average':Grade.objects.aggregate(v=Avg('value'))['v'],'risk':Student.objects.annotate(avg=Avg('grades__value')).filter(avg__lt=3),'recent':Grade.objects.select_related('student','assessment','assessment__subject').order_by('-updated_at')[:10]})
def catalog(request,model,formclass,title,template='attestation/catalog.html'):
 form=formclass(request.POST or None)
 if request.method=='POST' and form.is_valid(): form.save(); messages.success(request,'Запись сохранена.'); return redirect(request.path)
 return render(request,template,{'form':form,'items':model.objects.all(),'title':title})
@login_required
def students(request): return catalog(request,Student,StudentForm,'Обучающиеся')
@login_required
def subjects(request): return catalog(request,Subject,SubjectForm,'Дисциплины')
@login_required
def assessments(request): return catalog(request,Assessment,AssessmentForm,'Аттестации')
@login_required
def grades(request):
 form=GradeForm(request.POST or None)
 if request.method=='POST' and form.is_valid(): form.save(); messages.success(request,'Оценка сохранена.'); return redirect('grades')
 return render(request,'attestation/grades.html',{'form':form,'items':Grade.objects.select_related('student','assessment','assessment__subject').order_by('-updated_at')})
@login_required
def delete_grade(request,pk):
 obj=get_object_or_404(Grade,pk=pk)
 if request.method=='POST': obj.delete()
 return redirect('grades')
