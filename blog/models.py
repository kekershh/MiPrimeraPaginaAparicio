from django.db import models

class Client(models.Model):
    user = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=100)  # En producción usarías hash, pero para el curso está bien
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    city = models.CharField(max_length=100)
    fecha_registro = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user} | {self.email} | {self.city}"
    
    class Meta:
        verbose_name_plural = "Clients"

class Product(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)
    
    def __str__(self):
        return f"{self.nombre} - ${self.precio}"
    
    class Meta:
        verbose_name_plural = "Products"

class Order(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='orders')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    cantidad = models.IntegerField(default=1)
    precio_total = models.DecimalField(max_digits=10, decimal_places=2)
    fecha_orden = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.client.user} - {self.product.nombre} - ${self.precio_total}"
    
    class Meta:
        verbose_name_plural = "Orders"
        ordering = ['-fecha_orden']