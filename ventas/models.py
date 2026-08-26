from django.db import models
from core.models import Local, Usuario
from inventario.models import Producto


# VENTA
class Venta(models.Model):
    local = models.ForeignKey(Local, on_delete=models.CASCADE)
    usuario = models.ForeignKey(Usuario, on_delete=models.SET_NULL, null=True)

    total = models.DecimalField(max_digits=12, decimal_places=2)

    METODO_PAGO = (
        ('efectivo', 'Efectivo'),
        ('transferencia', 'Transferencia'),
        ('tarjeta', 'Tarjeta'),
    )
    metodo_pago = models.CharField(max_length=20, choices=METODO_PAGO)

    created_at = models.DateTimeField(auto_now_add=True)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return f"Venta {self.id} - {self.total}"


# DETALLE DE VENTA
class DetalleVenta(models.Model):
    venta = models.ForeignKey(Venta, on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)

    cantidad = models.IntegerField()
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f"{self.producto.nombre} x {self.cantidad}"


# CAJA
class Caja(models.Model):
    local = models.ForeignKey(Local, on_delete=models.CASCADE)

    fecha_apertura = models.DateTimeField()
    fecha_cierre = models.DateTimeField(null=True, blank=True)

    monto_inicial = models.DecimalField(max_digits=12, decimal_places=2)
    monto_final = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)

    abierta = models.BooleanField(default=True)

    def __str__(self):
        return f"Caja {self.local.nombre} - {'Abierta' if self.abierta else 'Cerrada'}"