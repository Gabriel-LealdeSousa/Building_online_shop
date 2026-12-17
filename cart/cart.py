from decimal import Decimal
from django.conf import settings
from shop.models import Product

class Cart:
    def __int__(self, request):
        """Iniciando carrinho de compras"""
        self.session = request.session
        cart = self.session.get(settings.CART_SESSION_ID)

        if not cart:
            #Salva o carro vazio na seção
            cart = self.session[settings.CART_SESSION_ID] = {}
        self.cart = cart

    def add(self, product, quantity=1, override_quantity=False):
        """
        Add um produto ao carrinho e atualiza a quantidade
        """
        product_id = str(product.id)

        if product_id not in self.cart: #Se o produto não esta em carrinho
            self.cart[product_id] = { #Quant add 0 e preço normal sem acrescimo
                'quantity': 0,
                'price': str(product.price)
            }

        if override_quantity: #Se add produto
            self.cart[product_id]['quantity'] = quantity

        else:
            self.cart[product_id]['quantity'] += quantity #Add novo elemento no carrinho
            self.save()


        def save(self): #função que salva produtos no carrinho
            #Salva a seção que add produtos no carrinho
            self.session.modified = True


        def remove(self, product):
            """
            Remove um produto do carrinho
            """
            product_id = str(product.id)

            if product_id in self.cart:
                del self.cart[product_id]
                self.save()

def __iter__(self):
                """
            Intera produtos no carrinho e busca produtos do banco de dados
                """
    products_ids = self.cart.keys()

                    #Busca o objeto produto e add no carro
        products = Product.objects.filter(id_in=products_ids)
        cart = self.cart.copy()

    for 
        

