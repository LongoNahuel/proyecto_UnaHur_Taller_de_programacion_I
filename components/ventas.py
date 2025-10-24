# -*- coding: utf-8 -*-
import csv
import random

VENTAS_FILE = "ventas.csv"

def generar_ventas(catalogo, cantidad_ventas=120):
    """
    Genera un archivo ventas.csv con 5 columnas:
    fecha, id_producto, producto, cantidad, precio_unitario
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
        writer = csv.DictWriter(f, fieldnames=campos)
        writer.writeheader()
        writer.writerows(ventas)

    return ventas


def cargar_ventas(ruta_archivo=VENTAS_FILE):
    """Carga ventas.csv y convierte cantidad→int y precio_unitario→float."""
    ventas = []

    with open(ruta_archivo, 'r', encoding='utf-8') as f:
        lector = csv.DictReader(f)
        for fila in lector:
            ventas.append({
                'fecha': fila['fecha'],
                'id_producto': fila['id_producto'],
                'producto': fila['producto'],
                'cantidad': int(fila['cantidad']),
                'precio_unitario': float(fila['precio_unitario'])
            })

    return ventas
