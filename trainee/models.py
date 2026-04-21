from django.db import models
from course.models import Course

class Trainee(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='trainees/', null=True, blank=True)

    def __str__(self):
        return self.name