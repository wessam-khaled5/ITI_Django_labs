from django.urls import path
from . import views
from .views import AddTraineeView, UpdateTraineeView, DeleteTraineeView

urlpatterns = [
    path('', views.trainee_list, name='trainee_list'),
    path('detail/<int:id>/', views.trainee_detail, name='trainee_detail'),

    path('add/', AddTraineeView.as_view(), name='add_trainee'),
    path('update/<int:pk>/', UpdateTraineeView.as_view(), name='update_trainee'),
    path('delete/<int:pk>/', DeleteTraineeView.as_view(), name='delete_trainee'),
]