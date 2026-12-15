from django.db import models

class Categories(models.Model):
    title = models.CharField(max_length=50, unique=True)
    status = models.BooleanField(default=True) #category is either available or not

    #auto saved when we insert the record in the database
    created_at = models.DateTimeField(auto_now_add=True)
    #updates each time we update the record in the database
    updated_at = models.DateTimeField(auto_now=True)

