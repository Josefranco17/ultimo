from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=200, verbose_name="Nombre de la Camiseta")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Precio")
    image_url = models.URLField(max_length=500, blank=True, null=True, verbose_name="URL de la Imagen")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.name
