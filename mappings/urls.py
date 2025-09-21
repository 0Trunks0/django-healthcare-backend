from django.urls import path
from . import views

urlpatterns = [
    path('', views.create_mapping, name='create_mapping'),
    path('list/', views.get_mappings, name='get_mappings'),
    path('<int:patient_id>/', views.get_patient_doctors, name='get_patient_doctors'),
    path('<int:pk>/delete/', views.delete_mapping, name='delete_mapping'),
]

