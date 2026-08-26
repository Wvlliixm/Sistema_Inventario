from django.contrib import admin
from .models import Producto, Inventario, MovimientoInventario

admin.site.register(Producto)
admin.site.register(Inventario)
admin.site.register(MovimientoInventario)