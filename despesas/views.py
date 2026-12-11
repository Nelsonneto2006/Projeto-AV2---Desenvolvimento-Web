
from django.shortcuts import render, redirect,get_object_or_404
from django.contrib import messages
from django.db.models import Sum
from .models import Despesa, Categoria
from .forms import DespesaForm, CategoriaForm

def dashboard(request):
    total_despesas = Despesa.objects.aggregate(
        total=Sum("valor")
    )["total"] or 0

    despesas_pagas = Despesa.objects.filter(
        status="paga"
    ).aggregate(
        total=Sum("valor")
    )["total"] or 0

    despesas_pendentes = Despesa.objects.filter(
        status="pendente"
    ).aggregate(
        total=Sum("valor")
    )["total"] or 0
    
    despesas_canceladas = Despesa.objects.filter(
        status="cancelada"
    ).aggregate(
        total=Sum("valor")
    )["total"] or 0

    quantidade_despesas = Despesa.objects.count()
    
    quantidade_pagas = Despesa.objects.filter(
        status="paga"
    ).count()

    quantidade_pendentes = Despesa.objects.filter(
        status="pendente"
    ).count()

    quantidade_canceladas = Despesa.objects.filter(
        status="cancelada"
    ).count()
    
    despesas_por_categoria = Despesa.objects.values(
    "categoria__nome"
    ).annotate(
        total=Sum("valor")
    ).order_by("categoria__nome")

    nomes_categorias = [
        item["categoria__nome"]
        for item in despesas_por_categoria
    ]

    valores_categorias = [
        float(item["total"])
        for item in despesas_por_categoria
    ]

    contexto = {
        "total_despesas": total_despesas,
        "despesas_pagas": despesas_pagas,
        "despesas_pendentes": despesas_pendentes,
        "quantidade_despesas": quantidade_despesas,
        "despesas_canceladas": despesas_canceladas,
        "nomes_categorias": nomes_categorias,
        "valores_categorias": valores_categorias,
        "quantidade_pagas": quantidade_pagas,
        "quantidade_pendentes": quantidade_pendentes,
        "quantidade_canceladas": quantidade_canceladas,
    }

    return render(request, "despesas/dashboard.html", contexto)



def listar_despesas(request):
    categorias = Categoria.objects.all()
    despesas = Despesa.objects.select_related("categoria").all()

    # Pesquisa por descrição
    busca = request.GET.get("busca", "")

    if busca:
        despesas = despesas.filter(descricao__icontains=busca)

    # Filtro por categoria
    categoria_id = request.GET.get("categoria", "")

    if categoria_id:
        despesas = despesas.filter(categoria_id=categoria_id)

    # Filtro por status
    status_selecionado = request.GET.get("status", "")

    if status_selecionado:
        despesas = despesas.filter(status=status_selecionado)
        
    # Ordenação das despesas
    ordenacao = request.GET.get("ordenacao", "")

    opcoes_ordenacao = {
        "data_recente": "-data",
        "data_antiga": "data",
        "maior_valor": "-valor",
        "menor_valor": "valor",
    }

    if ordenacao in opcoes_ordenacao:
        despesas = despesas.order_by(opcoes_ordenacao[ordenacao])

    contexto = {
    "despesas": despesas,
    "busca": busca,
    "categorias": categorias,
    "categoria_selecionada": categoria_id,
    "status_selecionado": status_selecionado,
    "ordenacao_selecionada": ordenacao,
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
        "titulo_formulario": "Editar Despesa",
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

def detalhar_despesa(request, pk):
    despesa = get_object_or_404(
        Despesa.objects.select_related("categoria"),
        pk=pk
    )

    contexto = {
        "despesa": despesa,
    }

    return render(request, "despesas/detalhes.html", contexto)

def listar_categorias(request):
    categorias = Categoria.objects.all()

    contexto = {
        "categorias": categorias,
    }

    return render(request, "despesas/listar_categorias.html", contexto)

def cadastrar_categoria(request):
    if request.method == "POST":
        form = CategoriaForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Categoria cadastrada com sucesso!")
            return redirect("listar_categorias")

    else:
        form = CategoriaForm()

    contexto = {
        "form": form,
    }

    return render(request, "despesas/formulario_categoria.html", contexto)