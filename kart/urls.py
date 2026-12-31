from django.urls import path

from . import views

app_name = 'kart'

urlpatterns = [
    path('', views.ana_sayfa, name='ana_sayfa'),
    path('hikayeler/', views.hikayeler, name='hikayeler'),
]
