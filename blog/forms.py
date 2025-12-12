from django import forms
from .models import Client, Product, Order

class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['user', 'password', 'email', 'phone', 'city']
        widgets = {
            'password': forms.PasswordInput(),
        }

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['nombre', 'descripcion', 'precio', 'stock']
        widgets = {
            'precio': forms.NumberInput(attrs={'step': '0.01', 'min': '0'}),
            'stock': forms.NumberInput(attrs={'min': '0'}),
        }

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['client', 'product', 'cantidad']  # ← Quitamos 'precio_total'
        widgets = {
            'cantidad': forms.NumberInput(attrs={'min': '1', 'value': '1'}),
        }

class BuscarClientForm(forms.Form):
    user = forms.CharField(max_length=100, required=False, label='Buscar por usuario')