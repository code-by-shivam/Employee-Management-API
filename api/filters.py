from django_filters import rest_framework as filters
from .models import Employee

class EmployeeFilter(filters.FilterSet):
    designation = filters.CharFilter(field_name='designation', lookup_expr='iexact')
    name = filters.CharFilter(field_name='name', lookup_expr='icontains')
    emp_id_min = filters.CharFilter(field_name='emp_id', lookup_expr='gte')
    emp_id_max = filters.CharFilter(field_name='emp_id', lookup_expr='lte')
    salary_min = filters.NumberFilter(field_name='salary', lookup_expr='gte')
    salary_max = filters.NumberFilter(field_name='salary', lookup_expr='lte')

    class Meta:
        model = Employee
        fields = []
