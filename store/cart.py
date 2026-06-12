from decimal import Decimal
from .models import Product

class Cart:
    def __init__(self, request):
        """Inicializa el carrito con la sesión del usuario."""
        self.session = request.session
        cart = self.session.get('cart')
        if not cart:
            cart = self.session['cart'] = {}
        self.cart = cart

    def add(self, product):
        """Agrega un producto al carrito."""
        product_id = str(product.id)
        if product_id not in self.cart:
            self.cart[product_id] = {'quantity': 0, 'price': str(product.price)}
        
        self.cart[product_id]['quantity'] += 1
        self.session.modified = True

    def get_total_items(self):
        """Retorna la cantidad total de artículos para el icono del Navbar."""
        return sum(item['quantity'] for item in self.cart.values())

    def __len__(self):
        """Permite que el HTML sepa cuántos artículos hay en total."""
        return sum(item['quantity'] for item in self.cart.values())

    def remove(self, product):
        """Elimina un producto del carrito."""
        product_id = str(product.id)
        if product_id in self.cart:
            del self.cart[product_id]
            self.session.modified = True
            
    def clear(self):
        """Vacía el carrito por completo (útil después de pagar)."""
        del self.session['cart']
        self.session.modified = True

    def __iter__(self):
        """Itera sobre los elementos del carrito para mostrarlos en la página."""
        product_ids = self.cart.keys()
        products = Product.objects.filter(id__in=product_ids)
        cart = self.cart.copy()
        for product in products:
            cart[str(product.id)]['product'] = product
        for item in cart.values():
            item['price'] = Decimal(item['price'])
            item['total_price'] = item['price'] * item['quantity']
            yield item
            
    def get_total_price(self):
        return sum(Decimal(item['price']) * item['quantity'] for item in self.cart.values())