from django.urls import path
from . import views

urlpatterns = [
    path('', views.trainee_list),
    path('add/', views.add_trainee),
    path('delete/<int:id>/', views.delete_trainee),
    path('update/<int:id>/', views.update_trainee),
    path('detail/<int:id>/', views.trainee_detail),
]