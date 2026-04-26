from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('xss/', views.xss_demo, name='xss_demo'),
    path('sql/', views.sql_demo, name='sql_demo'),
    path('no-csrf/', views.no_csrf, name='no_csrf'),
]
