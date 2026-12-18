from django.db import models
from django.core.validators import MinValueValidator,MaxValueValidator
class Student(models.Model):
 full_name=models.CharField('ФИО',max_length=180)
 group_name=models.CharField('Группа',max_length=40)
 email=models.EmailField('Email',blank=True)
 is_active=models.BooleanField('Обучается',default=True)
 def __str__(self): return f'{self.full_name} ({self.group_name})'
 class Meta: ordering=['group_name','full_name']; verbose_name='Обучающийся'; verbose_name_plural='Обучающиеся'
class Subject(models.Model):
 name=models.CharField('Дисциплина',max_length=120,unique=True)
 teacher=models.CharField('Преподаватель',max_length=120,blank=True)
 def __str__(self): return self.name
 class Meta: verbose_name='Дисциплина'; verbose_name_plural='Дисциплины'
class Assessment(models.Model):
 MONTHS=[(1,'Январь'),(2,'Февраль'),(3,'Март'),(4,'Апрель'),(5,'Май'),(6,'Июнь'),(7,'Июль'),(8,'Август'),(9,'Сентябрь'),(10,'Октябрь'),(11,'Ноябрь'),(12,'Декабрь')]
 subject=models.ForeignKey(Subject,on_delete=models.PROTECT,verbose_name='Дисциплина')
 month=models.PositiveSmallIntegerField('Месяц',choices=MONTHS)
 year=models.PositiveSmallIntegerField('Год')
 description=models.CharField('Комментарий',max_length=250,blank=True)
 def __str__(self): return f'{self.subject} — {self.get_month_display()} {self.year}'
 class Meta:
  constraints=[models.UniqueConstraint(fields=['subject','month','year'],name='unique_monthly_assessment')]
  verbose_name='Аттестация'; verbose_name_plural='Аттестации'
class Grade(models.Model):
 assessment=models.ForeignKey(Assessment,on_delete=models.CASCADE,related_name='grades',verbose_name='Аттестация')
 student=models.ForeignKey(Student,on_delete=models.CASCADE,related_name='grades',verbose_name='Обучающийся')
 value=models.PositiveSmallIntegerField('Оценка',validators=[MinValueValidator(2),MaxValueValidator(5)])
 comment=models.CharField('Комментарий',max_length=250,blank=True)
 updated_at=models.DateTimeField(auto_now=True)
 def __str__(self): return f'{self.student}: {self.value}'
 class Meta:
  constraints=[models.UniqueConstraint(fields=['assessment','student'],name='unique_student_grade_per_assessment')]
  verbose_name='Оценка'; verbose_name_plural='Оценки'
