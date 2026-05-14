from django.contrib.auth.forms import AuthenticationForm
from django.views.generic import ListView, CreateView
from .models import Produtos
from django.urls import reverse_lazy

class ProdutoListView(ListView):
    model = Produtos
    template_name = 'produto_list.html'

class ProdutoCreateview(CreateView):
    model = Produtos
    template_name = 'produto_form.html'
    fields = ['name','descricao','valor']
    fields = reverse_lazy('produto-list')


# Create your views here.
