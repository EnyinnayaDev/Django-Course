from rest_framework import serializers 
from .models import Student, Course, CourseRegistered

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['id', 'title', 'description']
        
class CourseRegisteredSerializer(serializers.ModelSerializer):
    course = CourseSerializer(read_only=True)

    class Meta:
        model = CourseRegistered
        fields = [
            'id',
            'course',
            'date_enrolled',
            'grade',
            'status'
        ]
class StudentSerializer(serializers.ModelSerializer):
    courses = CourseRegisteredSerializer(
    source='course_registrations',
    many=True,
    read_only=True
    )
    class Meta:
        model = Student
        fields = ['id', 'first_name', 'last_name', 'email', 'age', 'level', 'is_active', 'courses']
        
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