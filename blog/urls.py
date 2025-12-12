from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('crear-client/', views.crear_client, name='crear_client'),
    path('crear-product/', views.crear_product, name='crear_product'),
    path('crear-order/', views.crear_order, name='crear_order'),
    path('buscar-client/', views.buscar_client, name='buscar_client'),
]