from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .models import Trainee
from .serializers import TraineeSerializer


class TraineeListCreateAPIView(generics.ListCreateAPIView):
    """
    API view for listing all trainees and creating new trainees.
    
    - GET: Returns list of all trainees (no auth required)
    - POST: Creates a new trainee (requires authentication)
    """
    queryset = Trainee.objects.all()
    serializer_class = TraineeSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class TraineeRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    """
    API view for retrieving, updating, and deleting a specific trainee.
    
    - GET: Returns trainee details (no auth required)
    - PUT: Updates trainee (requires authentication)
    - DELETE: Deletes trainee (requires authentication)
    """
    queryset = Trainee.objects.all()
    serializer_class = TraineeSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
