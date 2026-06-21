from django.urls import path
from . import views

urlpatterns = [
    path('',views.index,name='index'),
    path('reverse/<int:row>/<int:col>/', views.reverse, name='reverse'),
    path('reset/', views.reset, name='reset'),
]