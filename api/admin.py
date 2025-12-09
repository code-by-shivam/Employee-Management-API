from django.contrib import admin
from .models import Employee

class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['emp_id', 'name', 'email', 'designation', 'department', 'salary', 'date_joined', 'is_active']
    list_filter = ['designation', 'department', 'is_active']
    search_fields = ['emp_id', 'name', 'email']

admin.site.register(Employee, EmployeeAdmin)
