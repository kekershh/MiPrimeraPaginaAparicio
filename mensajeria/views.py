from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages as django_messages
from .models import Mensaje

@login_required
def bandeja_entrada(request):
    mensajes = Mensaje.objects.filter(destinatario=request.user)
    no_leidos = mensajes.filter(leido=False).count()
    return render(request, 'mensajeria/bandeja_entrada.html', {
        'mensajes': mensajes,
        'no_leidos': no_leidos
    })

@login_required
def mensajes_enviados(request):
    mensajes = Mensaje.objects.filter(remitente=request.user)
    return render(request, 'mensajeria/mensajes_enviados.html', {'mensajes': mensajes})

@login_required
def ver_mensaje(request, pk):
    mensaje = get_object_or_404(Mensaje, pk=pk)
    
    # Verificar que el usuario sea el destinatario o remitente
    if request.user != mensaje.destinatario and request.user != mensaje.remitente:
        django_messages.error(request, 'No tienes permiso para ver este mensaje.')
        return redirect('bandeja_entrada')
    
    # Marcar como leído si es el destinatario
    if request.user == mensaje.destinatario and not mensaje.leido:
        mensaje.leido = True
        mensaje.save()
    
    return render(request, 'mensajeria/ver_mensaje.html', {'mensaje': mensaje})

@login_required
def enviar_mensaje(request, username=None):
    usuarios = User.objects.exclude(id=request.user.id)
    destinatario_inicial = None
    
    if username:
        destinatario_inicial = get_object_or_404(User, username=username)
    
    if request.method == 'POST':
        destinatario_id = request.POST.get('destinatario')
        asunto = request.POST.get('asunto')
        contenido = request.POST.get('contenido')
        
        destinatario = get_object_or_404(User, id=destinatario_id)
        
        Mensaje.objects.create(
            remitente=request.user,
            destinatario=destinatario,
            asunto=asunto,
            contenido=contenido
        )
        
        django_messages.success(request, f'Mensaje enviado a {destinatario.username}')
        return redirect('mensajes_enviados')
    
    return render(request, 'mensajeria/enviar_mensaje.html', {
        'usuarios': usuarios,
        'destinatario_inicial': destinatario_inicial
    })

@login_required
def eliminar_mensaje(request, pk):
    mensaje = get_object_or_404(Mensaje, pk=pk)
    
    # Solo el destinatario o remitente pueden eliminar
    if request.user == mensaje.destinatario or request.user == mensaje.remitente:
        mensaje.delete()
        django_messages.success(request, 'Mensaje eliminado.')
    else:
        django_messages.error(request, 'No tienes permiso para eliminar este mensaje.')
    
    return redirect('bandeja_entrada')