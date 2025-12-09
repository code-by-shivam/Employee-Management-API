from django.urls import path,include
from . import views
from rest_framework.routers import DefaultRouter

routers = DefaultRouter()
routers.register('employee',views.EmployeeViewSet)
urlpatterns = [
    # path("employee/",views.EmployeeList.as_view()),
    # path("employee/<int:pk>/",views.EmployeeDetails.as_view()),


    path("",include(routers.urls))
]