# -*- coding: utf-8 -*-
"""
Sistema de eCommerce - Seguridad Electrónica
Proyecto Taller de Programación I - UNaHur
Ejecución recomendada:
    python main.py
Luego (opcional):
    python menu.py   # para abrir el menú interactivo
"""

from components.catalogo import crear_catalogo_productos, cargar_productos
from components.ventas import generar_ventas, cargar_ventas
from components.reportes import generar_y_exportar_reporte, generar_informe_ventas_detallado

def banner(titulo: str):
    print("=" * 80)
    print(f" {titulo} ".center(80, "="))
    print("=" * 80)

def main():
    banner("DEMO COMPLETA DEL PROYECTO")

    # 1) Catálogo
    banner("MÓDULO 2: CREACIÓN DEL CATÁLOGO")
    catalogo = crear_catalogo_productos()
    print(f"Catálogo generado: {len(catalogo['productos'])} productos\n")

    # 2) Ventas (CSV con 5 columnas y 120 filas)
    banner("MÓDULO 3: GENERACIÓN DE VENTAS (CSV)")
    generar_ventas(catalogo, cantidad_ventas=120)
    print("ventas.csv generado (5 columnas exactas, ≥100 filas)\n")

    # 3) Carga de ventas para análisis
    banner("MÓDULO 5A: CARGA + REPORTE DE CONSIGNA")
    ventas = cargar_ventas("ventas.csv")
    generar_y_exportar_reporte(ventas, export_csv_resumen=True)
    print("Archivos de consigna listos: reporte_ventas.txt + (extra) reporte_resumen.csv\n")

    # 4) Informe extendido (por familia y detalle)
    banner("MÓDULO 5C: INFORME DETALLADO")
    productos = cargar_productos()
    generar_informe_ventas_detallado(ventas, productos)
    print("informe_ventas.txt generado (extendido)\n")

    # Resumen final
    banner("RESUMEN")
    print("Archivos generados:")
    print("  - productos.json (30 productos)")
    print("  - ventas.csv (120+ registros, 5 columnas exactas)")
    print("  - reporte_ventas.txt (formato consigna)")
    print("  - reporte_resumen.csv (extra)")
    print("  - informe_ventas.txt (informe extendido)")
    print("\nEjecución del menú interactivo (opcional):\n  python menu.py\n")

if __name__ == "__main__":
    main()
