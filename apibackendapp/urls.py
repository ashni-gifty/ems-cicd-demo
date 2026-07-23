#import DefaultRouter class to register routes(url path)
from rest_framework.routers import DefaultRouter 
#import all the views that we created 
from . import views 
from django.urls import path 
#create a router instance
router = DefaultRouter()

#register each router and point url and its corresponding views 
router.register(r'employees', views.EmployeeViewSet)
router.register(r'departments', views.DepartmentViewSet)
#router.register(r'users', views.UserViewSet)
router.register(r'userdetails', views.UserDetailsViewSet)
router.register(r'projects', views.ProjectViewSet)

#APIViews shouob be custom added to the url
urlpatterns = [
    path('signup/', views.SignupAPIView.as_view(),name="user-signup"), 
    path('login/', views.LoginAPIView.as_view(),name="user-login"), 
] 
#-> signup/ -> slash must

#convert the registered urls into url patterns list 
urlpatterns = router.urls + urlpatterns #-> append it to the existing urlpatterns list