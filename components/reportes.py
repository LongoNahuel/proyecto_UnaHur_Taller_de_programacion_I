# -*- coding: utf-8 -*-
from datetime import datetime, date
import csv
from typing import List, Dict, Any

from .analisis import (
    calcular_venta_total,
    producto_mas_vendido,
    top_5_productos_vendidos,
)

def generar_y_exportar_reporte(ventas: List[Dict[str, Any]], export_csv_resumen: bool = True) -> None:
    """
    Genera el reporte de la consigna:
      - reporte_ventas.txt (formato fijo)
      - (extra) reporte_resumen.csv con métricas clave
    """
    fact_total = calcular_venta_total(ventas)
    cant_unidades = sum(v['cantidad'] for v in ventas)
    prod_top = producto_mas_vendido(ventas)
    top5 = top_5_productos_vendidos(ventas)

    fecha_reporte = date.today().strftime("%d/%m/%Y")
    with open("reporte_ventas.txt", "w", encoding="utf-8") as rep:
        rep.write("--- Reporte de Ventas E-commerce ---\n\n")
        rep.write(f"Fecha del Reporte: {fecha_reporte}\n\n")
        rep.write("--- Resumen General ---\n")
        rep.write(f"Facturación Total: $ {fact_total:.2f}\n")
        rep.write(f"Cantidad Total de Unidades Vendidas: {cant_unidades}\n")
        rep.write(f"Producto Más Vendido: {prod_top}\n\n")
        rep.write("--- Top 5 Productos Más Vendidos ---\n")
        for i, nombre in enumerate(top5, 1):
            rep.write(f"{i}. {nombre}\n")
        rep.write("\n---------------------------------------\n")

    if export_csv_resumen:
        with open("reporte_resumen.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["metric", "value"])
            w.writerow(["facturacion_total", f"{fact_total:.2f}"])
            w.writerow(["unidades_totales", cant_unidades])
            w.writerow(["producto_mas_vendido", prod_top])
            for i, nombre in enumerate(top5, 1):
                w.writerow([f"top_{i}", nombre])

def generar_informe_ventas_detallado(ventas: List[Dict[str, Any]], productos: List[Dict[str, Any]]) -> None:
    """
    Genera informe_ventas.txt (extendido) con acumulados por familia y detalle completo.
    """
    productos_dict = {p['nombre']: p for p in productos}

    total_ventas = 0.0
    cantidad_total_productos = 0
    ventas_por_producto: Dict[str, Dict[str, Any]] = {}
    ventas_por_familia: Dict[str, Dict[str, Any]] = {}

    for v in ventas:
        cantidad = v['cantidad']
        subtotal = v['cantidad'] * v['precio_unitario']
        total_ventas += subtotal
        cantidad_total_productos += cantidad

        prod = v['producto']
        if prod not in ventas_por_producto:
            ventas_por_producto[prod] = {'cantidad': 0, 'total': 0.0, 'registros': 0}
        ventas_por_producto[prod]['cantidad'] += cantidad
        ventas_por_producto[prod]['total'] += subtotal
        ventas_por_producto[prod]['registros'] += 1

        if prod in productos_dict:
            familia = productos_dict[prod]['familia']
            if familia not in ventas_por_familia:
                ventas_por_familia[familia] = {'cantidad': 0, 'total': 0.0}
            ventas_por_familia[familia]['cantidad'] += cantidad
            ventas_por_familia[familia]['total'] += subtotal

    top_productos = sorted(ventas_por_producto.items(), key=lambda x: x[1]['cantidad'], reverse=True)[:5]
    fecha_actual = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    with open('informe_ventas.txt', 'w', encoding='utf-8') as informe:
        informe.write("=" * 80 + "\n")
        informe.write("INFORME DE VENTAS - SISTEMA eCOMMERCE\n".center(80))
        informe.write("Seguridad Electrónica\n".center(80))
        informe.write("=" * 80 + "\n\n")
        informe.write(f"Fecha de generación: {fecha_actual}\n")
        informe.write(f"Proyecto: Taller de Programación I - UNaHur\n")
        informe.write("\n" + "=" * 80 + "\n")
        informe.write("RESUMEN GENERAL DE VENTAS\n")
        informe.write("=" * 80 + "\n\n")

        informe.write(f"Total de registros de ventas:     {len(ventas):>10}\n")
        informe.write(f"Cantidad total de productos:      {cantidad_total_productos:>10} unidades\n")
        informe.write(f"Monto total vendido:              ${total_ventas:>10,.2f}\n")
        informe.write(f"Promedio por venta:               ${total_ventas/len(ventas):>10,.2f}\n")
        promedio_prod = (total_ventas/cantidad_total_productos) if cantidad_total_productos else 0
        informe.write(f"Promedio por producto vendido:    ${promedio_prod:>10,.2f}\n")

        informe.write("\n" + "=" * 80 + "\n")
        informe.write("VENTAS POR FAMILIA DE PRODUCTOS\n")
        informe.write("=" * 80 + "\n\n")

        for familia, datos in sorted(ventas_por_familia.items()):
            porcentaje = (datos['total'] / total_ventas * 100) if total_ventas else 0
            informe.write(f"{familia}:\n")
            informe.write(f"  Monto total:      ${datos['total']:>15,.2f} ({porcentaje:>5.1f}%)\n")
            informe.write(f"  Unidades vendidas: {datos['cantidad']:>14} unidades\n\n")

        informe.write("=" * 80 + "\n")
        informe.write("TOP 5 PRODUCTOS MÁS VENDIDOS\n")
        informe.write("=" * 80 + "\n\n")

        for i, (producto, datos) in enumerate(top_productos, 1):
            informe.write(f"{i}. {producto}\n")
            informe.write(f"   Cantidad vendida:     {datos['cantidad']:>6} unidades\n")
            informe.write(f"   Monto total:          ${datos['total']:>10,.2f}\n")
            informe.write(f"   Cantidad de ventas:     {datos['registros']:>6} registros\n")
            prom_venta = (datos['total']/datos['registros']) if datos['registros'] else 0
            informe.write(f"   Promedio por venta:   ${prom_venta:>10,.2f}\n\n")

        informe.write("=" * 80 + "\n")
        informe.write("DETALLE COMPLETO DE PRODUCTOS VENDIDOS\n")
        informe.write("=" * 80 + "\n\n")

        todos_productos = sorted(ventas_por_producto.items(), key=lambda x: x[1]['cantidad'], reverse=True)
        for producto, datos in todos_productos:
            porcentaje = (datos['cantidad'] / cantidad_total_productos * 100) if cantidad_total_productos else 0
            informe.write(f"{producto}\n")
            informe.write(f"  Cantidad: {datos['cantidad']:>4} unidades ({porcentaje:>5.1f}% del total)\n")
            informe.write(f"  Monto:    ${datos['total']:>10,.2f}\n\n")
