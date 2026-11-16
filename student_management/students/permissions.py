from rest_framework.permissions import BasePermission, SAFE_METHODS

class StudentPermission(BasePermission):
    
    def has_permission(self, request, view):
        # Allow read-only access for any request
        if request.method in SAFE_METHODS: #Same as get head and option:
            return True
        if request.method in ['POST', 'PUT', 'PATCH']:
            return request.user.is_authenticated
        if request.method == 'DELETE':
            return request.user.is_authenticated and request.user.is_staff
        return False
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        if request.user.is_staff:
            return True
        if request.method in ['PUT', 'PATCH']:
            return request.user.is_authenticated and obj.created_by == request.user
        return False