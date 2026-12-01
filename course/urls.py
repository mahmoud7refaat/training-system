from django.urls import path
from . import views

urlpatterns = [
    path('', views.CourseListView.as_view(), name='course_list'),
    path('add/', views.course_add, name='course_add'),
    path('<int:pk>/', views.CourseDetailView.as_view(), name='course_detail'),
    path('update/<int:pk>/', views.course_update, name='course_update'),
    path('delete/<int:pk>/', views.CourseDeleteView.as_view(), name='course_delete'),
]
