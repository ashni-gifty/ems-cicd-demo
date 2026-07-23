from django.db import models
from django.contrib.auth.models import User #-built-in django class
from django.db.models.signals import post_save
from django.dispatch import receiver
from rest_framework.authtoken.models import Token
from django.conf import settings

#
@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_auth_token(sender, instance=None, created=False,**kwargs):
    if created:
        Token.objects.create(user=instance)

# Create your models here.
# create model for department
class Department(models.Model):
    #auto filed class  - auto incrementing
    #pass primary_key=True  to the auto field class's constructor
    DepartmentID = models.AutoField(primary_key=True)
    DepartmentName = models.CharField(max_length=150)
    def __str__(self):
        return self.DepartmentName
   
# create model for Employee
class Employee(models.Model):
    EmployeeID = models.AutoField(primary_key=True)
    EmployeeName = models.CharField(max_length=150)
    Designation = models.CharField(max_length=150)
    DateOfJoining = models.DateField(max_length=150)    
    DepartmentID = models.ForeignKey(Department, on_delete=models.CASCADE)
    # on_delete=models.CASCADE IF A DepartmentIS Deleted then all the employee 
    # in the department will be automatically deleted
    Contact = models.CharField(max_length=150)
    IsActive = models.BooleanField(default=True)
    def __str__(self):
        return self.EmployeeName
    
# create model for UserDetails
class UserDetails(models.Model):
    #an 1-1 field mapping the user model built-in to django
    # we r not storing a single field here.user's complete instance
    # refering via reverse relationship
    user = models.OneToOneField(User, on_delete=models.CASCADE,
                                related_name='user_details')
    # in revrse relationship, the model will not be having the relationship field in class'User'
    PhoneNo =  models.CharField(max_length=25)
    email = models.EmailField() 
    def __str__(self):
        return self.user.username
    
# create model for projrect
class Project(models.Model):
    # M-M relationship  model, we cannot explicitly define
    #an field. Django will be refering to the default id field 
    name = models.CharField(max_length=200, unique = True)
    employees =  models.ManyToManyField(Employee, related_name='projects') #related_name -> will be used in serilizer later 
    def __str__(self):
        return self.name








