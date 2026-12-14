from django.contrib import admin
from .models import Category, Product

# Register your models here.
# Registra o modelo Category no painel administrativo do Django
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    # Colunas que vão aparecer na listagem de categorias
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug':('name',)}

# Registra o modelo Product no painel administrativo do Django
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    # Colunas exibidas na tabela de produtos
    list_display = [
        'name',
        'slug',
        'price',
        'available',
        'created',
        'updated'
        ]
    # Cria uma barra lateral para filtrar os produtos por esses campos
    list_filter = ['available', 'created', 'updated']

    # Permite editar o preço e a disponibilidade direto na lista, sem precisar abrir o produto
    list_editable = ['price', 'available']

    # Preenche o 'slug' automaticamente com base no 'name'
    prepopulated_fields = {'slug': ('name', )}
