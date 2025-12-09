from django.shortcuts import render,get_object_or_404
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Employee
from rest_framework import status
from .serializers import EmployeeSerializers
from rest_framework import mixins, generics,viewsets
from rest_framework.pagination import LimitOffsetPagination
from .filters import EmployeeFilter
from django_filters.rest_framework import DjangoFilterBackend



class MyPageNoPagination(LimitOffsetPagination):
    default_limit = 5
    max_limit = 50
# Create your views here.

#Class Based Views
# class EmployeeList(APIView):
#     def get(self,request):
#         employee = Employee.objects.all()
#         serializer = EmployeeSerializers(employee,many=True)
#         return Response(serializer.data,status=status.HTTP_200_OK)

#     def post(self,request):
#         serializer = EmployeeSerializers(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data,status=status.HTTP_201_CREATED)
#         return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

# class EmployeeDetails(APIView):
#     def get_object(self,pk):
#         return get_object_or_404(Employee, pk=pk)

#     def get(self, request, pk):
#         employee = self.get_object(pk)
#         serializer = EmployeeSerializers(employee)
#         return Response(serializer.data,status=status.HTTP_200_OK)
    
#     def put(self,request,pk):
#         employee = self.get_object(pk)
#         serializer = EmployeeSerializers(employee,data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data,status=status.HTTP_200_OK)
#         return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

#     def delete(self, request, pk):
#         employee = self.get_object(pk)
#         employee.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)


#Mixin
# class EmployeeList(mixins.ListModelMixin,mixins.CreateModelMixin, generics.GenericAPIView):
#     queryset = Employee.objects.all()
#     serializer_class = EmployeeSerializers

#     def get(self,request):
#         return self.list(request)

#     def post(self,request):
#         return self.create(request)

# class EmployeeDetails(mixins.ListModelMixin, mixins.RetrieveModelMixin, mixins.UpdateModelMixin, mixins.DestroyModelMixin,  generics.GenericAPIView):
#     queryset = Employee.objects.all()
#     serializer_class = EmployeeSerializers

#     def get(self,request,pk):
#         return self.retrieve(request,pk)
    
#     def put(self,request,pk):
#         return self.update(request,pk)
    
#     def delete(self,request,pk):
#         return self.destroy(request,pk)


# Generics
# class EmployeeList(generics.ListCreateAPIView):
#     queryset = Employee.objects.all()
#     serializer_class = EmployeeSerializers

# class EmployeeDetails(generics.RetrieveUpdateDestroyAPIView):
#     queryset = Employee.objects.all()
#     serializer_class = EmployeeSerializers
#     lookup_field = 'pk'

# ViewSets
# class EmployeeViewSet(viewsets.ViewSet):

#     def list(self,request):
#         employee = Employee.objects.all()
#         serializers = EmployeeSerializers(employee,many=True)
#         return Response(serializers.data,status=status.HTTP_200_OK)

#     def create(self,request):
#         serializers = EmployeeSerializers(data=request.data)
#         if serializers.is_valid():
#             serializers.save()
#             return Response(serializers.data,status=status.HTTP_201_CREATED)
#         return Response(serializers.errors)

#     def retrieve(self,request,pk):
#         employee = get_object_or_404(Employee,pk=pk)
#         serializers = EmployeeSerializers(employee)
#         return Response(serializers.data,status=status.HTTP_200_OK)
    
#     def update(self,request,pk):
#         employee = get_object_or_404(Employee,pk=pk)
#         serializer = EmployeeSerializers(employee,data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data,status=status.HTTP_200_OK)
#         return Response(serializer.errors)

#ModelViewSet
class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializers
    pagination_class = MyPageNoPagination
    filter_backends = [DjangoFilterBackend]
    filterset_class = EmployeeFilter



