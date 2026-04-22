from django.urls import path
from .api_views import CourseListCreateAPIView, CourseRetrieveUpdateDestroyAPIView

app_name = 'course_api'

urlpatterns = [
    path('', CourseListCreateAPIView.as_view(), name='course_list_create'),
    path('<int:pk>/', CourseRetrieveUpdateDestroyAPIView.as_view(), name='course_detail'),
]
