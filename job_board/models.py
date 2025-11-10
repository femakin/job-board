from django.db import models

# Create your models here.

# model => pyton class that represents a table in the database

# attributes => columns in the table

# methods => functions that can be called on the model

# instance => a single row in the table

# queryset => a collection of instances

# migration => a file that describes how to change the database schema

# admin => a user interface for managing the model


class JobPosting(models.Model):
    # id - starts at 1 and autoincrements
    title = models.CharField(max_length=100)
    description = models.TextField()
    company = models.CharField(max_length=100)
    salary = models.IntegerField()
    is_active = models.BooleanField(default=False)
    objects = models.Manager()  # Explicit declaration for linter

    def __str__(self):
        return f"{self.title} - {self.company} - Active: {self.is_active}"

# makemigrations
## -> creates instructions telling django how the db have chnaged
# migrate
## -> Applies the above changes


# CRUD Operations

# create 
# read
# update
# delete

# model manager -> obects

# JobPosting.objects.all()
# JobPosting.objects.get(id=1)
# JobPosting.objects.filter(company="abc tech")