from django.db import models
from course.models import Course

class Trainee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)
    age = models.PositiveIntegerField()
    courses = models.ManyToManyField(Course, related_name='trainees', blank=True)

    def __str__(self):
        return self.name
