from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),  
    path('crear-client/', views.crear_client, name='crear_client'),
    path('crear-product/', views.crear_product, name='crear_product'),
    path('crear-order/', views.crear_order, name='crear_order'),
    path('buscar-client/', views.buscar_client, name='buscar_client'),
    
    # URLs para Posts (CBV)
    path('posts/', views.PostListView.as_view(), name='post_list'),
    path('posts/<int:pk>/', views.PostDetailView.as_view(), name='post_detail'),
    path('posts/crear/', views.PostCreateView.as_view(), name='post_create'),
    path('posts/<int:pk>/editar/', views.PostUpdateView.as_view(), name='post_update'),
    path('posts/<int:pk>/eliminar/', views.PostDeleteView.as_view(), name='post_delete'),
]