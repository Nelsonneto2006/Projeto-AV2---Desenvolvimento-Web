
from django.shortcuts import render, redirect,get_object_or_404
from django.contrib import messages

from .models import Despesa
from .forms import DespesaForm


def listar_despesas(request):
    despesas = Despesa.objects.select_related("categoria").all()

    contexto = {
        "despesas": despesas,
    }

    return render(request, "despesas/listar.html", contexto)


def cadastrar_despesa(request):
    if request.method == "POST":
        form = DespesaForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Despesa cadastrada com sucesso!")
            return redirect("listar_despesas")

    else:
        form = DespesaForm()

    contexto = {
        "form": form,
    }

    return render(request, "despesas/formulario.html", contexto)

def editar_despesa(request, pk):
    despesa = get_object_or_404(Despesa, pk=pk)

    if despesa.status in ["paga", "cancelada"]:
        messages.error(
            request,
            "Não é possível editar uma despesa paga ou cancelada."
        )
        return redirect("listar_despesas")

    if request.method == "POST":
        form = DespesaForm(request.POST, instance=despesa)

        if form.is_valid():
            form.save()
            messages.success(request, "Despesa atualizada com sucesso!")
            return redirect("listar_despesas")
    else:
        form = DespesaForm(instance=despesa)

    contexto = {
        "form": form,
        "titulo_formulario": "Editar Despesa"
    }

    return render(request, "despesas/formulario.html", contexto)

def excluir_despesa(request, pk):
    despesa = get_object_or_404(Despesa, pk=pk)

    if request.method == "POST":
        if despesa.status == "paga":
            messages.error(
                request,
                "Não é possível excluir uma despesa paga."
            )
            return redirect("listar_despesas")

        despesa.delete()
        messages.success(request, "Despesa excluída com sucesso!")
        return redirect("listar_despesas")

    return redirect("listar_despesas")