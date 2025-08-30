from django.urls import path
from .views import clone_data

urlpatterns = [
    path('api/clone/', clone_data, name='clone-data'),
]
