from django.db import models

class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    categoria = models.CharField(max_length=50)
    precio_por_kg = models.DecimalField(max_digits=8, decimal_places=2)
    stock_kg = models.DecimalField(max_digits=10, decimal_places=2)
    proveedor = models.CharField(max_length=100)
    fecha_ingreso = models.DateField()
    fecha_caducidad = models.DateField()

    def __str__(self):
        return self.nombre 