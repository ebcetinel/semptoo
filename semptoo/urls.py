from django.urls import include, path

urlpatterns = [
    path('', include('kart.urls')),
]
