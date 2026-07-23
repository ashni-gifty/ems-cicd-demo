from django.test import TestCase
from rest_framework.test import APITestCase,APIClient
from .models import Employee, Department, Project
from datetime import date
from django.urls import reverse
from .serializers import EmployeeSerializer
from rest_framework import status

# Create your tests here.

#create the class for data setup
class EmployeeViewSetTest(APITestCase):
    #define the setup fn to setup the data for testing
    def setUp(self):
        #create a sample department object
        self.department = Department.objects.create(DepartmentName="HR")
        #create projects
        self.project1 = Project.objects.create(name="CMS")
        self.project2 = Project.objects.create(name="E-Commerce")
        #create a samaaple employee object
        self.employee = Employee.objects.create(
            EmployeeName="Jackie Chan",
            Designation = "Karatre Master",
            DateOfJoining = date(2026,7,16),
            DepartmentID = self.department,
            Contact = "1134567890",
            IsActive = True
            )
        #assign projects to employees
        self.employee.projects.set([self.project1, self.project2])
        #assign client property to APIClient class object
        self.client = APIClient()

    #TEST CASE1 : listing of all the employees
    def test_employee_list(self):
        #step1: define url and get response 
        url = reverse('employee-list')
        response = self.client.get(url)

        #step2: create objects for employee models and employee serializer
        employees = Employee.objects.all()
        serializer =EmployeeSerializer(employees, many = True)

        #step3: compare for the status and the data
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, serializer.data)



    #TEST CASE2 : testing employee details
    def test_employee_details(self):
        url = reverse('employee-detail',args=[self.employee.EmployeeID])
        response = self.client.get(url)
        serializer =EmployeeSerializer(self.employee)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        #AssertionError: 200 != 201
        self.assertEqual(response.data, serializer.data)

    #TEST CASE3 : testing employee deletion
    def test_employee_delete(self):
        url = reverse('employee-detail',args=[self.employee.EmployeeID])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Employee.objects.count(),0)

    #TEST CASE4 : testing employee creation
    def test_employee_create(self):
        url = reverse('employee-list')
        data={
            "EmployeeName": "Jackieeee",
            "Designation": "Master",
            "DateOfJoining": "2026-07-16",
            "Contact": "1134567890",
            "IsActive": True,
            "DepartmentID": self.department.DepartmentID,
            "projects": [1,2]
           
        }
        response = self.client.post(url, data, format='json') #post
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Employee.objects.count(),2)


