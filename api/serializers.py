from .models import Employee
from rest_framework import serializers
from rest_framework.serializers import ModelSerializer


class EmployeeSerializers(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = "__all__"

    def validate_email(self,value):
        domain = value.split("@")[-1]
        if domain.lower() != "company.com":
            raise serializers.ValidationError(f"Email must be @company.com ")
        return value
    
    def validate_salary(self,value):
        if value <= 0:
            raise serializers.ValidationError("Salary must be positive.")
        return value

    def validate_emp_id(self, value):
        if not value.startswith("EMP") or not value[3:].isdigit():
            raise serializers.ValidationError("emp_id must be in format 'EMP' followed by numbers.")
        return value
