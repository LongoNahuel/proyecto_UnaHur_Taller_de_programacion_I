# -*- coding: utf-8 -*-
import csv
import random
from typing import List, Dict, Any

VENTAS_FILE = "ventas.csv"

def generar_ventas(catalogo: Dict[str, List[Dict[str, Any]]], cantidad_ventas: int = 120) -> List[Dict[str, Any]]:
    """
    Genera ventas.csv con 5 columnas exactas y >=100 registros.
    Columnas: fecha,id_producto,producto,cantidad,precio_unitario
    """
    productos = catalogo['productos']
    ventas = []
    for _ in range(cantidad_ventas):
        p = random.choice(productos)
        ventas.append({
            'fecha': f"2025-{random.randint(1,12):02d}-{random.randint(1,28):02d}",
            'id_producto': p['codigo'],
            'producto': p['nombre'],
            'cantidad': random.randint(1, 10),
            'precio_unitario': f"{p['precio']:.2f}"
        })
    with open(VENTAS_FILE, 'w', newline='', encoding='utf-8') as f:
        campos = ['fecha', 'id_producto', 'producto', 'cantidad', 'precio_unitario']
        w = csv.DictWriter(f, fieldnames=campos)
        w.writeheader()
        w.writerows(ventas)
    return ventas

def cargar_ventas(ruta_archivo: str = VENTAS_FILE) -> List[Dict[str, Any]]:
    """Carga ventas.csv convirtiendo cantidad->int y precio_unitario->float."""
    ventas: List[Dict[str, Any]] = []
    with open(ruta_archivo, 'r', encoding='utf-8') as f:
        lector = csv.DictReader(f)
        for fila in lector:
            ventas.append({
                'fecha': fila['fecha'],
                'id_producto': fila['id_producto'],
                'producto': fila['producto'],
                'cantidad': int(fila['cantidad']),
                'precio_unitario': float(fila['precio_unitario']),
            })
    return ventas
