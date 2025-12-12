from django.shortcuts import render, redirect
from .models import Client, Product, Order
from .forms import ClientForm, ProductForm, OrderForm, BuscarClientForm

def index(request):
    return render(request, 'blog/index.html')

def crear_client(request):
    if request.method == 'POST':
        form = ClientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = ClientForm()
    return render(request, 'blog/create_client.html', {'form': form})

def crear_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = ProductForm()
    return render(request, 'blog/create_product.html', {'form': form})

def crear_order(request):
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            # Calcular el precio total automáticamente
            order.precio_total = order.product.precio * order.cantidad
            order.save()
            return redirect('index')
    else:
        form = OrderForm()
    return render(request, 'blog/create_order.html', {'form': form})

def buscar_client(request):
    resultados = []
    if request.method == 'GET':
        form = BuscarClientForm(request.GET)
        if form.is_valid():
            user = form.cleaned_data.get('user')
            if user:
                resultados = Client.objects.filter(user__icontains=user)
    else:
        form = BuscarClientForm()
    
    return render(request, 'blog/lookup_client.html', {'form': form, 'resultados': resultados})