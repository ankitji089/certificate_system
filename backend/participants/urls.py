from django.urls import path
from .views import dashboard, add_participant, generate_certificate


urlpatterns = [

    path('', dashboard, name="dashboard"),

    path('add/', add_participant, name="add_participant"),

    path(
        'certificate/<int:pk>/',
        generate_certificate,
        name="generate_certificate"
    ),

]