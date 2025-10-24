# -*- coding: utf-8 -*-
from datetime import datetime

def calcular_venta_total(ventas):
    """Devuelve la suma total facturada (cantidad × precio_unitario)."""
    return sum(v['cantidad'] * v['precio_unitario'] for v in ventas)


def producto_mas_vendido(ventas):
    """Devuelve el nombre del producto con más unidades vendidas."""
    acumulado = {}
    for v in ventas:
        acumulado[v['producto']] = acumulado.get(v['producto'], 0) + v['cantidad']
    return max(acumulado, key=acumulado.get) if acumulado else ""


def top_5_productos_vendidos(ventas):
    """Devuelve una lista con los 5 productos más vendidos (por unidades)."""
    acumulado = {}
    for v in ventas:
        acumulado[v['producto']] = acumulado.get(v['producto'], 0) + v['cantidad']
    ordenados = sorted(acumulado.items(), key=lambda x: x[1], reverse=True)
    return [nombre for nombre, _ in ordenados[:5]]


def ventas_por_rango_fechas(ventas, fecha_inicio, fecha_fin):
    """Filtra ventas entre fecha_inicio y fecha_fin (formato YYYY-MM-DD, inclusive)."""
    fi = datetime.strptime(fecha_inicio, "%Y-%m-%d").date()
    ff = datetime.strptime(fecha_fin, "%Y-%m-%d").date()
    return [v for v in ventas if fi <= datetime.strptime(v['fecha'], "%Y-%m-%d").date() <= ff]
