from django.urls import path
from .api_views import TraineeListCreateAPIView, TraineeRetrieveUpdateDestroyAPIView

app_name = 'trainee_api'

urlpatterns = [
    path('', TraineeListCreateAPIView.as_view(), name='trainee_list_create'),
    path('<int:pk>/', TraineeRetrieveUpdateDestroyAPIView.as_view(), name='trainee_detail'),
]
