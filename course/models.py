from django.db import models

# Create your models here.

class Course(models.Model):
    title=models.CharField()
    instructor=models.CharField()
    duration=models.IntegerField(help_text="Duration in hours")
    level=models.CharField(choices=[('beginner', 'Beginner'),
                                ('intermediate', 'Intermediate'),
                                ('advanced', 'Advanced'),], default='beginner')


    def __str__(self):
        return self.title