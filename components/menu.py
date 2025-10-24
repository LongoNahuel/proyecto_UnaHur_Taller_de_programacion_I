# -*- coding: utf-8 -*-
from .catalogo import cargar_productos
from .ventas import cargar_ventas
from .analisis import (
    calcular_venta_total,
    top_5_productos_vendidos,
    producto_mas_vendido,
)

def _imprimir_catalogo(productos):
    """Muestra el catálogo completo o filtrado por consola."""
    print("\nCATÁLOGO COMPLETO\n" + "-" * 80)
    for p in productos:
        print(
            f"[{p['id']:02d}] {p['codigo']} | {p['nombre']} | {p['familia']} > {p['subfamilia']} "
            f"| $ {p['precio']:.2f} | stock: {p['stock']}"
        )
    print("-" * 80 + "\n")


def _buscar_por_familia(productos, familia):
    """Filtra productos por familia (insensible a mayúsculas/minúsculas)."""
    return [p for p in productos if p['familia'].strip().lower() == familia.strip().lower()]


def run_menu():
    """Menú interactivo simple (usa datos de los archivos generados)."""
    try:
        productos = cargar_productos()
    except Exception as e:
        print(f"Error cargando productos: {e}")
        productos = []

    try:
        ventas = cargar_ventas()
    except Exception as e:
        print(f"Error cargando ventas: {e}")
        ventas = []

    while True:
        print("=" * 80)
        print(" MENÚ PRINCIPAL ".center(80, "="))
        print("=" * 80)
        print("1) Ver catálogo completo de productos")
        print("2) Buscar productos por familia")
        print("3) Ver estadísticas de ventas")
        print("4) Información del sistema")
        print("0) Salir")

        op = input("Elegí una opción: ").strip()

        if op == "1":
            _imprimir_catalogo(productos)

        elif op == "2":
            fam = input("Ingresá el nombre de la familia (Cámaras / Grabadoras / Switch): ").strip()
            filtrados = _buscar_por_familia(productos, fam)
            if not filtrados:
                print("No se encontraron productos para esa familia.\n")
            else:
                _imprimir_catalogo(filtrados)

        elif op == "3":
            if not ventas:
                print("No hay ventas cargadas.\n")
                continue
            total = calcular_venta_total(ventas)
            top = top_5_productos_vendidos(ventas)
            top1 = producto_mas_vendido(ventas)
            print("\nESTADÍSTICAS DE VENTAS\n" + "-" * 80)
            print(f"Facturación Total: $ {total:.2f}")
            print(f"Producto Más Vendido: {top1}")
            print("Top 5 Productos:")
            for i, n in enumerate(top, 1):
                print(f"  {i}. {n}")
            print("-" * 80 + "\n")

        elif op == "4":
            print("\nINFORMACIÓN DEL SISTEMA\n" + "-" * 80)
            print(f"Productos cargados: {len(productos)}")
            print(f"Ventas cargadas: {len(ventas)}")
            print("Archivos: productos.json, ventas.csv, reporte_ventas.txt, reporte_resumen.csv, informe_ventas.txt\n")

        elif op == "0":
            print("Saliendo… ¡gracias!")
            break

        else:
            print("Opción inválida.\n")


if __name__ == "__main__":
    run_menu()
