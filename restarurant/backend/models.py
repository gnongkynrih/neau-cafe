from django.db import models

#Model class name should be singular and capitalized, while the table name in the database will be pluralized automatically by Django
class Category(models.Model):
    title = models.CharField(max_length=50, unique=True, db_index=True )
    status = models.BooleanField(default=True) #category is either available or not

    #auto saved when we insert the record in the database
    created_at = models.DateTimeField(auto_now_add=True)
    #updates each time we update the record in the database
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Categories" #tells Django to use "Categories" instead of "Categorys" in the admin interface
        ordering = ['title'] #orders the categories by title in ascending order

