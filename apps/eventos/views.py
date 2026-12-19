from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from .models import Evento, Inscricao
from .forms import EventoForm


@login_required
def home(request):
    eventos = Evento.objects.all().order_by("data_evento", "horario")
    inscritos = set(
        Inscricao.objects.filter(usuario=request.user).values_list("evento_id", flat=True)
    )
    return render(request, "home.html", {"eventos": eventos, "inscritos": inscritos})


@login_required
def novo_evento(request):
    if request.method == "POST":
        form = EventoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("novo_evento_sucesso")
    else:
        form = EventoForm()
    return render(request, "novo_evento.html", {"form": form})


@login_required
def novo_evento_sucesso(request):
    return render(request, "novo_evento_sucesso.html")


@login_required
def alterar_evento(request, codigo_evento):
    evento = get_object_or_404(Evento, codigo_evento=codigo_evento)
    if request.method == "POST":
        form = EventoForm(request.POST, instance=evento)
        if form.is_valid():
            form.save()
            return redirect("alterar_evento_sucesso")
    else:
        form = EventoForm(instance=evento)
    # fora do else: se o formulário for inválido, a página reaparece com os erros
    return render(request, "alterar_evento.html", {"form": form, "evento": evento})


@login_required
def alterar_evento_sucesso(request):
    return render(request, "alterar_eventos_sucesso.html")


@login_required
def excluir_evento(request, codigo_evento):
    evento = get_object_or_404(Evento, codigo_evento=codigo_evento)
    evento.delete()
    return redirect("home")


@login_required
@require_POST
def inscrever_evento(request, codigo_evento):
    """Inscreve o usuário no evento. Se já estava inscrito, cancela a inscrição."""
    evento = get_object_or_404(Evento, codigo_evento=codigo_evento)
    inscricao, criada = Inscricao.objects.get_or_create(usuario=request.user, evento=evento)
    if not criada:
        inscricao.delete()
    return redirect("home")