from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
from django.urls import path
from .views import *
from .api_views import *
from .api_views import StudentListCreateAPIView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

router = DefaultRouter()
router.register('viewsets/students', StudentViewSet, basename='student')
urlpatterns = [
    path("", student_list, name="student_list"),
    path("create/", student_create, name="student_create"),
    path("students/<int:student_id>/update/", student_update, name="student_update"),
    path("students/<int:student_id>/delete/", student_delete, name="student_delete"),
    path("students/<int:student_id>/model-form/update/", student_update_model_form, name="student_update_model_form"),
    path("students/model-form/create/", student_create_model_form, name="student_create_model_form"),
    path("login/", user_login, name="login"),
    path("logout/", user_logout, name="logout"),
    path("is_authenticated/", is_authenticated, name="is_authenticated"),
    path("user_register/", user_register, name="user_register"),
    path("test/", StudentTestView.as_view(), name="test"),
    path("home/", StudentHomeView.as_view(), name="home"),
    path("cbv/detail/<int:pk>/", StudentDetailView.as_view(), name="cbv_student_detail"),
    path("cbv/list/", StudentListView.as_view(), name="cbv_student_list"),
    path("cbv/create/", StudentCreateView.as_view(), name="cbv_student_create"),
    path("cbv/update/<int:pk>/", StudentUpdateView.as_view(), name="cbv_student_update"),
    path("cbv/delete/<int:pk>/", StudentDeleteView.as_view(), name="cbv_student_delete"),
    path("api/students/", student_api, name="student_api"),
    path("api/students/<int:pk>/", student_detail_api, name="student_detail_api"),
    path("api/students/<int:pk>/update/", student_update_api, name="student_update_api"),
    path("api/students/<int:pk>/delete/", student_delete_api, name="student_delete_api"),
    path("api/cbv/students/", StudentAPIView.as_view(), name="student_class_based_api"),
    path("api/cbv/students/<int:pk>/", StudentDetailAPIView.as_view(), name="student_detail_class_based_api"),
    path("api/gcbv/students/", StudentListCreateAPIView.as_view(), name="student_generic_list_create_api"),
    path("api/gcbv/students/<int:pk>/", StudentRetrieveUpdateDestroyAPIView.as_view(), name="student_generic_retrieve_update_destroy_api"),
    path("api/token/", obtain_auth_token, name="api_token_auth"),
    path("api/token/jwt/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/jwt/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
]

urlpatterns += router.urls