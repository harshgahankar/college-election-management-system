from django.db import models

class Voter(models.Model):
    name = models.CharField(max_length=100)
    student_id = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=100, default="password123")
    has_voted = models.BooleanField(default=False)

class Candidate(models.Model):
    name = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    votes = models.IntegerField(default=0)
    
class ElectionStatus(models.Model):
    is_active = models.BooleanField(default=True)
