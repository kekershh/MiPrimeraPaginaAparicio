from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.contrib.auth.models import User
from .models import Client, Product, Order, Post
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

# Vistas basadas en clases para Posts
class PostListView(ListView):
    model = Post
    template_name = 'blog/post_list.html'
    context_object_name = 'posts'
    paginate_by = 10

class PostDetailView(DetailView):
    model = Post
    template_name = 'blog/post_detail.html'
    context_object_name = 'post'

class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    template_name = 'blog/post_form.html'
    fields = ['titulo', 'subtitulo', 'contenido', 'imagen']
    success_url = reverse_lazy('post_list')
    
    def form_valid(self, form):
        form.instance.autor = self.request.user
        return super().form_valid(form)

class PostUpdateView(LoginRequiredMixin, UpdateView):
    model = Post
    template_name = 'blog/post_form.html'
    fields = ['titulo', 'subtitulo', 'contenido', 'imagen']
    success_url = reverse_lazy('post_list')
    
    def get_queryset(self):
        return Post.objects.filter(autor=self.request.user)

class PostDeleteView(LoginRequiredMixin, DeleteView):
    model = Post
    template_name = 'blog/post_confirm_delete.html'
    success_url = reverse_lazy('post_list')
    
    def get_queryset(self):
        return Post.objects.filter(autor=self.request.user)

def about(request):
    return render(request, 'blog/about.html')