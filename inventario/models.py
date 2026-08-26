from django.db import models
from core.models import Local, Cliente


# PRODUCTO
class Producto(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=150)
    sku = models.CharField(max_length=50)
    costo = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.nombre} ({self.sku})"


# INVENTARIO (por local)
class Inventario(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    local = models.ForeignKey(Local, on_delete=models.CASCADE)

    stock = models.IntegerField(default=0)
    precio_venta = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        unique_together = ('producto', 'local')

    def __str__(self):
        return f"{self.producto.nombre} - {self.local.nombre}"


# MOVIMIENTOS (historial)
class MovimientoInventario(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    local = models.ForeignKey(Local, on_delete=models.CASCADE)

    TIPO_MOVIMIENTO = (
        ('creacion', 'Creación'),
        ('venta', 'Venta'),
        ('ajuste', 'Ajuste'),
        ('eliminacion_venta', 'Eliminación de venta'),
    )

    tipo = models.CharField(max_length=30, choices=TIPO_MOVIMIENTO)

    stock_antes = models.IntegerField()
    stock_despues = models.IntegerField()
    diferencia = models.IntegerField()

    referencia_id = models.IntegerField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.producto.nombre} - {self.tipo}"