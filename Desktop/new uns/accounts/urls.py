from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.index, name="uns"),
    path('hello/',views.helloworld, name='hello'),
]