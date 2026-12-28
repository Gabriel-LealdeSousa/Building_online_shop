from django.shortcuts import get_object_or_404, render
from .models import Category, Product
from cart.forms import CartAddProductForm


# View que lista todos os produtos ou filtra por uma categoria específica
def product_list(request, category_slug=None):
    category = None
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)

    # Verifica se foi passada uma categoria na URL
    if category_slug:
        # Busca a categoria pelo slug ou retorna erro 404 se não existir
        category = get_object_or_404(Category, slug=category_slug)
        # Filtra a lista de produtos mantendo apenas os dessa categoria
        products = products.filter(category=category)

    # Envia os dados para o template HTML e renderiza a página
    return render(
        request,
        'shop/product/list.html',
        {
            'category': category,
            'categories': categories,
            'products': products
        }
    )


# View que exibe a página de detalhes de um único produto
def product_detail(request, id, slug):
    # Busca o produto pelo ID e pelo slug (garantindo que esteja disponível)
    product = get_object_or_404(
        Product, id=id, slug=slug, available=True
    )
    cart_product_form = CartAddProductForm()

    # Renderiza o template de detalhes enviando o produto e o formulário do carrinho
    return render(
        request,
        'shop/product/detail.html',
        {
            'product': product,
            'cart_product_form': cart_product_form
        }
    )