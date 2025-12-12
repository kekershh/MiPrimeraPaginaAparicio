from django.contrib import admin
from .models import Client, Product, Order

@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ['user', 'email', 'phone', 'city', 'fecha_registro']
    search_fields = ['user', 'email', 'city']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'precio', 'stock']
    search_fields = ['nombre']

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['client', 'product', 'cantidad', 'precio_total', 'fecha_orden']
    list_filter = ['fecha_orden']
    search_fields = ['client__user', 'product__nombre']