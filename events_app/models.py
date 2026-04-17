from django.db import models
from django.forms import ValidationError 

class Category(models.Model): #admin managed, user can't create/modify
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()

    def __str__(self):
        return self.name

class Event(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    location = models.CharField(max_length=255)
    start_datetime = models.DateTimeField()
    end_datetime = models.DateTimeField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE) #cat del, all del
    contact_name = models.CharField(max_length=100)
    contact_email = models.EmailField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_approved = models.BooleanField(default=False) #not approved by default 
    approved_at = models.DateTimeField(null=True, blank=True)

    def clean(self): 
        if self.end_datetime <= self.start_datetime:
            raise ValidationError("End time must be later than start time!")
    
    def __str__(self):
        return self.title