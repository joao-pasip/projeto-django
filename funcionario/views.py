from django.shortcuts import render, redirect, get_object_or_404
from .models import Funcionario
from .forms import FuncionariosForm


# LISTAR
def listar_funcionarios(request):
    funcionarios = Funcionario.objects.all()
    return render(
        request,
        "website/funcionarios.html",
        {"funcionarios": funcionarios},
    )


# CADASTRAR
def cadastrar_funcionarios(request):
    form = FuncionariosForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("listar_funcionarios")
    return render(request, "website/cadastrar.html", {"form": form})


# DETALHES
def detalhes_funcionarios(request, id):
    funcionario = get_object_or_404(Funcionario, id=id)
    return render(
        request,
        "website/detalhesFuncionario.html",
        {"funcionario": funcionario},
    )


# EDITAR
def editar_funcionarios(request, id):
    funcionario = get_object_or_404(Funcionario, id=id)
    form = FuncionariosForm(request.POST or None, instance=funcionario)
    if form.is_valid():
        form.save()
        return redirect("listar_funcionarios")
    return render(
        request,
        "website/editar.html",
        {"form": form, "funcionario": funcionario},
    )


# EXCLUIR
def excluir_funcionarios(request, id):
    funcionario = get_object_or_404(Funcionario, id=id)
    if request.method == "POST":
        funcionario.delete()
        return redirect("listar_funcionarios")
    return render(
        request,
        "website/confirmar_exclusao.html",
        {"funcionario": funcionario},
    )
