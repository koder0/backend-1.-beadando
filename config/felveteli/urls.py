from django.contrib import admin
from django.urls import path, include
from . import views

app_name = 'felveteli'

urlpatterns = [
    path('', views.index),
    path('feltoltes/', views.feltoltes, name='feltoltes'),
    path('torles/<int:kivFelv>', views.torles, name="torles"),
]