import csv

from django.http import HttpResponse
from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, TemplateView, UpdateView
from clientes.forms import ClienteForm, EnderecoForm
from clientes.models import Cliente

# Create your views here.
class HomeView(TemplateView):
    template_name = "home.html"


class ClienteCreateView(CreateView):
    model = Cliente
    form_class = ClienteForm
    template_name = "form-cliente.html"
    success_url = "/clientes/"

    def get_context_data(self, **kwargs):
        context = super(ClienteCreateView, self).get_context_data(**kwargs)
        context["form"] = ClienteForm()
        context["endereco_form"] = EnderecoForm()
        return context

    def post(self, request, *args, **kwargs):
        cliente_form = ClienteForm(data=request.POST)
        endereco_form = EnderecoForm(data=request.POST)
        if cliente_form.is_valid() and endereco_form.is_valid():
            endereco = endereco_form.save()
            cliente = cliente_form.save(commit=False)
            cliente.endereco = endereco
            cliente.save()
            return HttpResponseRedirect(reverse("cliente_lista"))


class ClienteListView(ListView):
    model = Cliente
    template_name = "lista-clientes.html"

    def get_queryset(self):
        termo_pesquisa = self.request.GET.get("pesquisa", "").strip()
        queryset = Cliente.objects.select_related("endereco").all()

        if termo_pesquisa:
            queryset = queryset.filter(nome__icontains=termo_pesquisa)

        return queryset


class ClienteDetailView(DetailView):
    model = Cliente
    template_name = "detalhes-cliente.html"

    def get_queryset(self):
        return Cliente.objects.select_related("endereco")


def exportar_clientes_csv(request):
    response = HttpResponse(content_type="text/csv; charset=utf-8")
    response["Content-Disposition"] = 'attachment; filename="clientes.csv"'
    response.write("\ufeff")

    writer = csv.writer(response, delimiter=';')
    writer.writerow(["Nome", "Email", "CEP", "Rua", "Bairro", "Cidade", "UF"])

    clientes = Cliente.objects.select_related("endereco").all().order_by("nome")
    for cliente in clientes:
        writer.writerow([
            cliente.nome,
            cliente.email,
            cliente.endereco.cep if cliente.endereco else "",
            cliente.endereco.rua if cliente.endereco else "",
            cliente.endereco.bairro if cliente.endereco else "",
            cliente.endereco.cidade if cliente.endereco else "",
            cliente.endereco.estado if cliente.endereco else "",
        ])

    return response

class ClienteUpdateView(UpdateView):
    model = Cliente
    form_class = ClienteForm
    template_name = "form-cliente.html"
    success_url = reverse_lazy("cliente_lista")

    def get_context_data(self, **kwargs):
        context = super(ClienteUpdateView, self).get_context_data(**kwargs)
        context["form"] = ClienteForm(instance=self.object)
        context["endereco_form"] = EnderecoForm(instance=self.object.endereco)
        return context

    def post(self, request, *args, **kwargs):
        cliente = Cliente.objects.get(id=kwargs["pk"])
        cliente_form = ClienteForm(data=request.POST or None, instance=cliente)
        endereco_form = EnderecoForm(data=request.POST or None, instance=cliente.endereco)
        if cliente_form.is_valid() and endereco_form.is_valid():
            endereco = endereco_form.save()
            cliente = cliente_form.save(commit=False)
            cliente.endereco = endereco
            cliente.save()
            return HttpResponseRedirect(reverse("cliente_lista"))
        
class ClienteDeleteView(DeleteView):
    model = Cliente
    template_name = "remover-cliente.html"
    success_url = reverse_lazy("cliente_lista")

    def post(self, request, *args, **kwargs):
        cliente = Cliente.objects.get(id=kwargs["pk"])
        cliente.endereco.delete()
        cliente.delete()
        return HttpResponseRedirect(reverse("cliente_lista"))