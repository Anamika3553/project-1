

# Create your models here.
import datetime

from django.db import models


class Product(models.Model):
    product_id = models.CharField(max_length=30, unique=True)
    product_name = models.CharField(max_length=30)
    product_description = models.TextField(max_length=400)
    product_category = models.CharField(max_length=30)
    product_image = models.ImageField(upload_to='images/')

    def __str__(self):
        return self.product_id
    
    
class Contact(models.Model):
    name = models.CharField(max_length=30)
    email = models.EmailField(max_length=30)   
    message = models.TextField(max_length=400)
    date_time = models.DateTimeField(("date"),default= datetime.datetime.today)
    def __str__(self):
        return self.email
    