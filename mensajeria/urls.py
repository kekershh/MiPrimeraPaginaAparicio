from django.urls import path
from . import views

urlpatterns = [
    path('bandeja/', views.bandeja_entrada, name='bandeja_entrada'),
    path('enviados/', views.mensajes_enviados, name='mensajes_enviados'),
    path('enviar/', views.enviar_mensaje, name='enviar_mensaje'),
    path('enviar/<str:username>/', views.enviar_mensaje, name='enviar_mensaje_a'),
    path('mensaje/<int:pk>/', views.ver_mensaje, name='ver_mensaje'),
    path('mensaje/<int:pk>/eliminar/', views.eliminar_mensaje, name='eliminar_mensaje'),
]