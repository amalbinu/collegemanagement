from django.db import models
from django.contrib.auth.models import User

class Course(models.Model):
    course_name = models.CharField(max_length=100)
    course_fee = models.IntegerField()

    def __str__(self):
        return self.course_name

class Teacher(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    address = models.TextField()
    age = models.IntegerField()
    contact = models.CharField(max_length=15)
    image = models.ImageField(upload_to='teacher/')

    def __str__(self):
        return self.user.username

class Student(models.Model):
    fullname = models.CharField(max_length=100)
    address = models.TextField()
    age = models.IntegerField()
    joining_date = models.DateField()

    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    def __str__(self):
        return self.fullname

class AdminProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    address = models.TextField(blank=True, null=True)
    age = models.IntegerField(blank=True, null=True)
    contact = models.CharField(max_length=15, blank=True, null=True)
    image = models.ImageField(upload_to='admin/', blank=True, null=True)

    def __str__(self):
        return self.user.username