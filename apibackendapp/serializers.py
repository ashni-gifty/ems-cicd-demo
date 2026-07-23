#import the required libraries 
#import serializers module
from rest_framework import serializers
#import all the models that we created so far 
from .models import Employee, Department, UserDetails, Project 
#alse import the User model from django 
from django.contrib.auth.models import User, Group #User - class
import re  #-re module
from django.contrib.auth.hashers import make_password
#create aserializer for signup/registration of the user
#during the signup automatically assign the user to a group
#greate group user save -> token automatically created 
class SignupSerializer(serializers.ModelSerializer):
    #step1 : add a custom field for group name 
    group_name = serializers.CharField(write_only = True,required = False)
    #used for saving user,write only
    #user can be saved without this field so required = False

    #step2:override the create method to handle custom user registration
    def create(self, validated_data): #validated_data-> via API
        self.group_name = validated_data.pop("group_name",None)
        #since the default create was hashing/encrypting 
        validated_data["password"] = make_password(validated_data.get("password"))
        #call the create() form django
        #add the user to the group
        user = super(SignupSerializer,self).create(validated_data)
        if self.group_name:
            group,created = Group.objects.get_or_create(name = self.group_name)
            #add the user to the group
            user.groups.add(group)
        return user
    
    class Meta:
        model = User
        fields = ['username','password','group_name']


class LoginSerializer(serializers.ModelSerializer):
    username = serializers.CharField()
    password =  serializers.CharField(write_only=True)
    class Meta:
        model = User
        fields = ['username','password']   


#create serializers for the models we created 
#create DepartmentSerializer class by inheriting ModelSerializer
class DepartmentSerializer(serializers.ModelSerializer):
    #provide another nested class calles Meta 
    #Meta class will contain the Meta data (demographic)
    class Meta:
        model = Department
        fields = '__all__'

# create a small serializer just to provide project details
class ProjectListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        #we only need selected fields
        fields = ('id','name')

#create separate fns for validation and later include then in the respective serializer
def name_length_validation(employeeName):
    if len(employeeName)<5:
        raise serializers.ValidationError("Name should be atleast 5 chars!!!")
    return employeeName

#create separate fns for validation and later include then in the respective serializer
def name_format_validation(employeeName):
    if not re.match("^[A-Za-z]+$",employeeName):
        raise serializers.ValidationError("Name should be in chars!!!")
    return employeeName

#output
# {
#     "EmployeeName": [
#         "Name should be atleast 5 chars!!!",
#         "Name should be in chars!!!"
#     ]
# }
class EmployeeSerializer(serializers.ModelSerializer):
    # EmployeeName = serializers.CharField(max_length=150,
    #     validators=[name_length_validation,name_format_validation])

    #create a read only field 
    #get only during post/puy/patch
    # DepartmentName = serializers.CharField(
    #     source="DepartmentID.DepartmentName",    #DepartmentID ->is used in employee model
    #     read_only=True
    # )
                # {
                #     "EmployeeID": 1,
                #     "DepartmentName": "marketing",
                #     "EmployeeName": "TestEmployee1",
                #     "Designation": "manager",
                #     "DateOfJoining": "2026-07-13",
                #     "Contact": "8015745785",
                #     "IsActive": true,
                #     "DepartmentID": 2
                # },
    
    #deptid , dept name in nested json
    Department = DepartmentSerializer(
        source="DepartmentID",
        read_only=True
    )
                # {
                #     "EmployeeID": 1,
                #     "Department": {
                #         "DepartmentID": 2,
                #         "DepartmentName": "marketing"
                #     },
                #     "EmployeeName": "TestEmployee1",
                #     "Designation": "manager",
                #     "DateOfJoining": "2026-07-13",
                #     "Contact": "8015745785",
                #     "IsActive": true,
                #     "DepartmentID": 2
                # },
    #FOR READ - FOR GET REQUEST
    #create an instance of an EmployeeProjectSerializer
    #to add it as aread-only nestedview
    projects = ProjectListSerializer(many = True,
        read_only=True
    )
    project_ids = serializers.PrimaryKeyRelatedField(
        queryset = Project.objects.all(), source= 'projects', many = True, required = False
    )
    class Meta:
        model = Employee
        fields = '__all__'

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        #fields = '__all__'
        fields = ('id','username')


class UserDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserDetails
        fields = '__all__'

# create a small serializer just to provide employee details
class EmployeeProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        #we only need selected fields
        fields = ('EmployeeID','EmployeeName')

class ProjectSerializer(serializers.ModelSerializer):
    #create an instance of an EmployeeProjectSerializer
    #to add it as aread-only nestedview
    employee_details = EmployeeProjectSerializer(
        source="employees",many = True,
        read_only=True
    )
    class Meta:
        model = Project
        fields = ('id','name','employees','employee_details')
    # output 
    #[
    # {
    #     "id": 1,
    #     "name": "college management",
    #     "employees": [
    #         1
    #     ],
    #     "employee_details": [
    #         {
    #             "EmployeeID": 1,
    #             "EmployeeName": "TestEmployee1"
    #         }
    #     ]
    # },