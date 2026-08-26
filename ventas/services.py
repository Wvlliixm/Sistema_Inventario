from django.db import transaction
from inventario.models import Inventario, MovimientoInventario
from .models import Venta, DetalleVenta


@transaction.atomic
def crear_venta(local, usuario, productos, metodo_pago):
    """
    productos = [
        {
            'producto': producto_obj,
            'cantidad': 2
        },
        ...
    ]
    """

    total = 0

    # Crear venta vacía
    venta = Venta.objects.create(
        local=local,
        usuario=usuario,
        total=0,
        metodo_pago=metodo_pago
    )

    for item in productos:
        producto = item['producto']
        cantidad = item['cantidad']

        # Obtener inventario con bloqueo
        inventario = Inventario.objects.select_for_update().get(
            producto=producto,
            local=local
        )

        stock_antes = inventario.stock
        
        if cantidad > stock_antes:
            raise Exception(f"Stock insuficiente para {producto.nombre}")

        stock_despues = stock_antes - cantidad

        precio = inventario.precio_venta
        subtotal = precio * cantidad

        # Crear detalle
        DetalleVenta.objects.create(
            venta=venta,
            producto=producto,
            cantidad=cantidad,
            precio_unitario=precio,
            subtotal=subtotal
        )

        # Actualizar stock
        inventario.stock = stock_despues
        inventario.save()

        # Crear movimiento
        MovimientoInventario.objects.create(
            producto=producto,
            local=local,
            tipo='venta',
            stock_antes=stock_antes,
            stock_despues=stock_despues,
            diferencia=-cantidad,
            referencia_id=venta.id
        )

        total += subtotal

    # Actualizar total venta
    venta.total = total
    venta.save()

    return venta