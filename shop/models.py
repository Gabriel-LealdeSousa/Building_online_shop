# Importa o módulo de modelos do Django, base para criar tabelas no banco de dados
from django.db import models
from django.urls import reverse

# Create your models here.
# Define o modelo (tabela) de Categorias
class Category(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)

    # Classe interna para configurações extras (metadados) do modelo Category
    class Meta:
        # Define a ordenação padrão das consultas em ordem alfabética pelo nome
        ordering = ['name']
        # Cria um índice no banco de dados para acelerar buscas e ordenações pelo campo 'name'
        indexes = [
            models.Index(fields=['name']),
        ]
        verbose_name = 'category'
        verbose_name_plural = 'categories'

    # Define como o objeto será exibido em texto (ex: no Django Admin ou no terminal)
    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('shop:product_list_by_category', args=[self.slug])

# Define o modelo (tabela) de Produtos
class Product(models.Model):
    category = models.ForeignKey(
        Category,                 # Modelo pai referenciado
        related_name='products',  # Permite acessar os produtos a partir da categoria (ex: categoria.products.all())
        on_delete=models.CASCADE  # Se a categoria for deletada, todos os produtos dela também serão removidos
    )
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200)
    image = models.ImageField(
        upload_to='products/%y/%m/%d',
        blank=True
    )
    description = models.TextField(blank=True) #Descrição produto
    price = models.DecimalField(max_digits=10, decimal_places=2) #Preço do produto
    available = models.BooleanField(default=True) #Está disponivel ?
    created = models.DateTimeField(auto_now_add=True) #Criado
    updated = models.DateTimeField(auto_now=True) #Implementado

    class Meta:
        ordering = ['name']
        indexes = [
            models.Index(fields=['id', 'slug']),
            models.Index(fields=['name']),
            models.Index(fields=['-created']),
        ]
    # Representação em texto do produto (exibe o nome do produto)
    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('shop:product_detail', args=[self.id, self.slug])

    
