from django.db import models
from course.models import Course
# Create your models here.
class Trainee(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField()
    course = models.ForeignKey(
    Course,
    on_delete=models.CASCADE,
    null=True,
    blank=True
)
    def __str__(self):
        return self.name