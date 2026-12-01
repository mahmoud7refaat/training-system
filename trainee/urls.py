from django.urls import path
from . import views

urlpatterns = [
    path('', views.TraineeListView.as_view(), name='trainee_list'),
    path('add/', views.trainee_add, name='trainee_add'),
    path('<int:pk>/', views.TraineeDetailView.as_view(), name='trainee_detail'),
    path('update/<int:pk>/', views.trainee_update, name='trainee_update'),
    path('delete/<int:pk>/', views.TraineeDeleteView.as_view(), name='trainee_delete'),
]
