from django.urls import path
from . import views 

urlpatterns = [
    path('', views.func, name='func'),
    path("counter", views.counter, name="counter")
]