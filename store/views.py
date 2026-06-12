from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from .cart import Cart
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

def poblar_camisetas():
    """Agrega camisetas de ejemplo automáticamente si la tienda está vacía."""
    if Product.objects.count() == 0:
        camisetas_demo = [
            {"name": "Camiseta Argentina Campeón 2022", "price": "89.99", "image_url": "https://assets.adidas.com/images/h_840,f_auto,q_auto,fl_lossy,c_fill,g_auto/d88ae2138faf49be8f73af050106197b_9366/Camiseta_Titular_Argentina_3_Estrellas_2022_Blanco_IB3593_01_laydown.jpg"},
            {"name": "Camiseta Real Madrid Local 23/24", "price": "95.00", "image_url": "https://assets.adidas.com/images/h_840,f_auto,q_auto,fl_lossy,c_fill,g_auto/6198df46ea5d481dae98af7400b2184e_9366/Camiseta_Local_Real_Madrid_23-24_Blanco_HR3796_01_laydown.jpg"},
            {"name": "Camiseta Inter Miami CF 23/24", "price": "85.00", "image_url": "https://assets.adidas.com/images/h_840,f_auto,q_auto,fl_lossy,c_fill,g_auto/202c4620fbe74ffeb308af8e01083e9b_9366/Camiseta_Local_Inter_Miami_CF_23-24_Rosa_JE9741_01_laydown.jpg"},
            {"name": "Camiseta Arsenal Local 23/24", "price": "90.00", "image_url": "https://assets.adidas.com/images/h_840,f_auto,q_auto,fl_lossy,c_fill,g_auto/887e59b20b2d41b590e0af6a01004655_9366/Camiseta_Local_Arsenal_23-24_Rojo_HR6929_01_laydown.jpg"}
        ]
        for c in camisetas_demo:
            Product.objects.create(name=c['name'], price=c['price'], image_url=c['image_url'])

def home(request):
    """Renderiza el catálogo de camisetas y el conteo del carrito."""
    # Revisamos si hay productos, si no, los creamos automáticamente para que no tengas que hacerlo a mano
    poblar_camisetas()
    
    products = Product.objects.all()
    cart = Cart(request)
    
    return render(request, 'index.html', {
        'products': products,
        'cart_items_count': cart.get_total_items()
    })

def add_to_cart(request, product_id):
    """Agrega un producto específico y redirige al inicio."""
    if request.method == 'POST':
        Cart(request).add(get_object_or_404(Product, id=product_id))
    return redirect('home')

def remove_from_cart(request, product_id):
    """Elimina un producto específico del carrito."""
    Cart(request).remove(get_object_or_404(Product, id=product_id))
    return redirect('cart_detail')

def clear_cart(request):
    """Vacía todo el carrito con un solo clic."""
    Cart(request).clear()
    return redirect('cart_detail')

def checkout(request):
    """Simula el procesamiento del pedido y vacía el carrito."""
    Cart(request).clear()
    return render(request, 'checkout.html')

def cart_detail(request):
    """Renderiza la página del resumen del carrito de compras."""
    cart = Cart(request)
    return render(request, 'cart.html', {
        'cart': cart,
        'cart_items_count': cart.get_total_items()
    })

def register(request):
    """Renderiza y maneja el registro de nuevos usuarios."""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user) # Inicia sesión automáticamente después de registrarse
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})
