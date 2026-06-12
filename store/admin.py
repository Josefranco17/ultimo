from django.contrib import admin
from .models import Product

# Registramos el modelo Product para que aparezca en el panel de administrador
admin.site.register(Product)