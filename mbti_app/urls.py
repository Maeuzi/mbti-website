from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('quiz/', views.quiz, name='quiz'),
    path('calculate/', views.calculate_result, name='calculate'),
    path('result/<int:result_id>/', views.result, name='result'),
    path('stats/', views.stats, name='stats'),
]
