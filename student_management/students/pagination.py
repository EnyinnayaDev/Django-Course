from rest_framework.pagination import PageNumberPagination, LimitOffsetPagination, CursorPagination

class StudentLimitOffsetPagination(LimitOffsetPagination):
    default_limit = 10
    max_limit = 50

class StudentPagination(PageNumberPagination):
    page_size = 10  # Number of students per page
    page_size_query_param = 'page_size'  # Allow clients to set the page size
    max_page_size = 50  # Maximum number of students per page
    
class StudentCursorPagination(CursorPagination):
    page_size = 3
    ordering = '-created_at'