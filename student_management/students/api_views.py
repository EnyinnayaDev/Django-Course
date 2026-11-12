from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

@api_view(['GET'])
def student_api(request):
    return Response({"message": "Welcome to the Student API!",
                     "application": "Student Management System",
                     "version": "1.0"}, status=status.HTTP_200_OK)