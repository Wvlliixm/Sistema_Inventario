import json
from django.shortcuts import render, redirect
from inventario.models import Producto
from core.models import Local, Usuario
from .services import crear_venta


def pos_view(request):
    productos = Producto.objects.all()

    if request.method == 'POST':
        data = json.loads(request.POST.get('productos'))

        local = Local.objects.first()
        usuario = Usuario.objects.first()

        productos_venta = []

        for item in data:
            producto = Producto.objects.get(id=item['id'])
            productos_venta.append({
                'producto': producto,
                'cantidad': item['cantidad']
            })

        crear_venta(
            local=local,
            usuario=usuario,
            productos=productos_venta,
            metodo_pago='efectivo'
        )

        return redirect('pos')

    return render(request, 'ventas/pos.html', {
        'productos': productos
    })