from django.urls import path
from . import views

urlpatterns = [
    path('', views.create_doctor, name='create_doctor'),
    path('list/', views.get_doctors, name='get_doctors'),
    path('<int:pk>/', views.get_doctor, name='get_doctor'),
    path('<int:pk>/update/', views.update_doctor, name='update_doctor'),
    path('<int:pk>/delete/', views.delete_doctor, name='delete_doctor'),
]

