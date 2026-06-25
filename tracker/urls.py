from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('delete-income/<int:id>/', views.delete_income, name='delete_income'),
    path('delete-expense/<int:id>/', views.delete_expense, name='delete_expense'),
]