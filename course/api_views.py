from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .models import Course
from .serializers import CourseSerializer


class CourseListCreateAPIView(generics.ListCreateAPIView):
    """
    API view for listing all courses and creating new courses.
    
    - GET: Returns list of all courses (no auth required)
    - POST: Creates a new course (requires authentication)
    """
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class CourseRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    """
    API view for retrieving, updating, and deleting a specific course.
    
    - GET: Returns course details (no auth required)
    - PUT: Updates course (requires authentication)
    - DELETE: Deletes course (requires authentication)
    """
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
