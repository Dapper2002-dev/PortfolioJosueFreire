from django.urls import path 
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('portfolio-details', views.portfolio_details, name='portfolio-details'),

]
