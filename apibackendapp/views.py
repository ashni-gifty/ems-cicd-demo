#from django.shortcuts import render

#from django.shortcuts import render
from rest_framework import viewsets, filters, permissions, status
#coz we are going to create views based on viewsets 
from .models import Department, User, UserDetails, Employee ,Project
from .serializers import SignupSerializer, LoginSerializer, ProjectSerializer, DepartmentSerializer, EmployeeSerializer, UserSerializer, UserDetailsSerializer 
from rest_framework.views import APIView
from rest_framework.authtoken.models import Token
from rest_framework.response import Response
from django.contrib.auth import authenticate
# Create your views here.

#create a customised SignupAPIView by inheriting the APIView class
class SignupAPIView(APIView):
    #signup shouldbe accesible to all users without authorization
    permission_classes = [permissions.AllowAny]
    #define custom post function to handle registration/signup
    def post(self,request):
        #create an instance of the respective serializer class
        serializer = SignupSerializer(data = request.data)
        if serializer.is_valid():
            #save it using serializer -> get the created token
            user = serializer.save()
            #get the created token
            token,created = Token.objects.get_or_create(user=user)
            #json response to the sent back to the user
            return Response({
                "user_id": user.id,
                "username":user.username,
                "token":token.key,
                "role":user.groups.all()[0].id if user.groups.exists() else None
            },status.HTTP_201_CREATED)
        else:
            return Response({
                'status':status.HTTP_400_BAD_REQUEST, 
                'data':serializer.errors,
            },status.HTTP_400_BAD_REQUEST);


#create a customised LoginView by inheriting the APIView class
class LoginAPIView(APIView):
    #signup shouldbe accesible to all users without authorization
    permission_classes = [permissions.AllowAny]
    #define custom post function to handle registration/signup
    def post(self,request):
        #create an instance of the respective serializer class
        serializer = LoginSerializer(data = request.data)
        if serializer.is_valid():
            #get username and password from the data and try custom login
            username = serializer.validated_data["username"]
            password = serializer.validated_data["password"]
            #authenticate function
            user = authenticate(request, username=username,password=password)
            #if successfully validated, authenticate() will return a valid user obj else None
            if user is not None:
                #get the token of the valid user and send it along with the json response
                token = Token.objects.get(user=user) #.get(user=  -> get fns keyword argument
                response = {
                    "status":status.HTTP_200_OK,
                    "message":"success",
                    "username":user.username,
                    "token":token.key,
                    "role":user.groups.all()[0].id if user.groups.exists() else None
                }
                return Response(response,status=status.HTTP_200_OK)
            else:
                response = {"status":status.HTTP_401_UNAUTHORIZED,
                            "message":"So Sorry !!! Invalid username and password"}
                return Response(response, status=status.HTTP_401_UNAUTHORIZED)   
        
        else:
            return Response({
                'status':status.HTTP_400_BAD_REQUEST, 
                'data':serializer.errors,
            },status.HTTP_400_BAD_REQUEST);           

#create DepartmentViewSet class by inheriting ModelViewSet from viewsets module
class DepartmentViewSet(viewsets.ModelViewSet):
    #create a queryset object from the model to retrieve all the objects of the class also define the serializer class 
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    #to bypass the permission for login
    permission_classes = []
    #permission_classes = [permissions.IsAuthenticated]

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    #add search functionality for employee
    filter_backends = [filters.SearchFilter]
    search_fields = ['EmployeeName','Designation']
    permission_classes = []

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = []

class UserDetailsViewSet(viewsets.ModelViewSet):
    queryset = UserDetails.objects.all()
    serializer_class = UserDetailsSerializer
    permission_classes = []

class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = []
