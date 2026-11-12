from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ['id', 'first_name', 'last_name', 'email', 'age', 'level']
        
    def validate_age(self, value):
        if not (1 <= value <= 120):
            raise serializers.ValidationError("Age must be between 1 and 120.")
        else:
            return value
        
    def valid_name(self, name):
        name = name.strip()
        if not name.isalpha():
            raise serializers.ValidationError("Name must contain only alphabetic characters.")
        return name
    
    def validate_first_name(self, value):
        return self.valid_name(value)
    def validate_last_name(self, value):
        return self.valid_name(value)