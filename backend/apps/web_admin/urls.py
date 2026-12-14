from django.urls import path
from . import views

app_name = 'web_admin'

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
]