# -*- coding: utf-8 -*-
from datetime import datetime
from typing import List, Dict, Any

def calcular_venta_total(ventas: List[Dict[str, Any]]) -> float:
    """Suma total facturada (cantidad * precio_unitario)."""
    return sum(v['cantidad'] * v['precio_unitario'] for v in ventas)

def producto_mas_vendido(ventas: List[Dict[str, Any]]) -> str:
    """Nombre del producto con más unidades vendidas."""
    acum = {}
    for v in ventas:
        acum[v['producto']] = acum.get(v['producto'], 0) + v['cantidad']
    return max(acum, key=acum.get) if acum else ""

def top_5_productos_vendidos(ventas: List[Dict[str, Any]]) -> List[str]:
    """Lista con los 5 nombres de productos más vendidos (por unidades)."""
    acum = {}
    for v in ventas:
        acum[v['producto']] = acum.get(v['producto'], 0) + v['cantidad']
    orden = sorted(acum.items(), key=lambda x: x[1], reverse=True)
    return [nombre for nombre, _ in orden[:5]]

def ventas_por_rango_fechas(ventas: List[Dict[str, Any]], fecha_inicio: str, fecha_fin: str) -> List[Dict[str, Any]]:
    """Filtra ventas entre fecha_inicio y fecha_fin (YYYY-MM-DD), inclusive."""
    fi = datetime.strptime(fecha_inicio, "%Y-%m-%d").date()
    ff = datetime.strptime(fecha_fin, "%Y-%m-%d").date()
    return [v for v in ventas if fi <= datetime.strptime(v['fecha'], "%Y-%m-%d").date() <= ff]
