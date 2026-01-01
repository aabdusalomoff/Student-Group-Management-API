from django.urls import path

from .views import GroupDetailAPIView, GroupListAPIView, StudentListAPIView, StudentDetailAPIView, AssignGroupAPIView

urlpatterns = [
    path('groups/', GroupListAPIView.as_view(), name='groups'),
    path('groups/<int:pk>/', GroupDetailAPIView.as_view(), name='group-detail'),
    path('students/', StudentListAPIView.as_view(), name='students'),
    path('students/<int:pk>/', StudentDetailAPIView.as_view(), name='student-detail'),
    path('students/assign/', AssignGroupAPIView.as_view(), name='assign-student'),
]