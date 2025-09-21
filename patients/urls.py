from django.urls import path
from . import views

urlpatterns = [
    path('', views.create_patient, name='create_patient'),
    path('list/', views.get_patients, name='get_patients'),
    path('<int:pk>/', views.get_patient, name='get_patient'),
    path('<int:pk>/update/', views.update_patient, name='update_patient'),
    path('<int:pk>/delete/', views.delete_patient, name='delete_patient'),
]

