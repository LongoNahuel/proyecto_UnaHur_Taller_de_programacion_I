# -*- coding: utf-8 -*-
from components.catalogo import crear_catalogo_productos, cargar_productos
from components.ventas import generar_ventas, cargar_ventas
from components.reportes import generar_y_exportar_reporte, generar_informe_ventas_detallado

def main():
    catalogo = crear_catalogo_productos()
    print(f"Catálogo generado: {len(catalogo['productos'])} productos\n")

    generar_ventas(catalogo, cantidad_ventas=120)
    print("ventas.csv generado (5 columnas exactas, ≥100 filas)\n")

    ventas = cargar_ventas("ventas.csv")
    generar_y_exportar_reporte(ventas, export_csv_resumen=True)
    print("Archivos de consigna listos: reporte_ventas.txt + (extra) reporte_resumen.csv\n")

    productos = cargar_productos()
    generar_informe_ventas_detallado(ventas, productos)
    print("informe_ventas.txt generado (extendido)\n")

    print("Archivos generados:")
    print("  - productos.json (30 productos)")
    print("  - ventas.csv (120+ registros, 5 columnas exactas)")
    print("  - reporte_ventas.txt (formato consigna)")
    print("  - reporte_resumen.csv (extra)")
    print("  - informe_ventas.txt (informe extendido)")
    print("\nEjecución del menú interactivo (opcional):\n  python menu.py\n")

if __name__ == "__main__":
    main()
