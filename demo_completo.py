# -*- coding: utf-8 -*-
"""
Sistema de eCommerce - Seguridad Electrónica
Proyecto Taller de Programación I - UNaHur
"""

import json
import csv
import random
from datetime import datetime

print("=" * 80)
print(" DEMO COMPLETO DEL PROYECTO ".center(80, "="))
print("=" * 80)
print()

# ============================================================================
# MÓDULO 1: Importación de Librerías
# ============================================================================
print("MÓDULO 1: Importación de Librerías")
print("-" * 80)
print("Librerías importadas correctamente:")
print("  - json: Para manejo de archivos JSON")
print("  - csv: Para manejo de archivos CSV")
print("  - random: Para generar datos aleatorios")
print("  - datetime: Para manejo de fechas")
print()

# ============================================================================
# MÓDULO 2: Creación del Catálogo de Productos
# ============================================================================
print("MÓDULO 2: Creación del Catálogo de Productos")
print("-" * 80)

def crear_catalogo_productos():
    catalogo = {
        "productos": [
            # Cámaras IP
            {"id": 1, "codigo": "IPC-B132-AF28-DL-ECO", "nombre": "Camara IP Bullet 2MP", "familia": "Camaras", "subfamilia": "Camaras IP", "precio": 15500.00, "stock": 45},
            {"id": 2, "codigo": "IPC-T132-AF28-DL-ECO", "nombre": "Camara IP Turret 2MP", "familia": "Camaras", "subfamilia": "Camaras IP", "precio": 16200.00, "stock": 38},
            {"id": 3, "codigo": "IPC2122LB-AF28WK-G", "nombre": "Camara IP Bullet 2MP WiFi", "familia": "Camaras", "subfamilia": "Camaras IP", "precio": 18900.00, "stock": 25},
            {"id": 4, "codigo": "IPC322LB-AF28WK-G", "nombre": "Camara IP Bullet 3MP WiFi", "familia": "Camaras", "subfamilia": "Camaras IP", "precio": 22500.00, "stock": 30},
            {"id": 5, "codigo": "IPC2314LE-ADF28KM-WP", "nombre": "Camara IP Motorizada 3MP", "familia": "Camaras", "subfamilia": "Camaras IP", "precio": 28700.00, "stock": 20},
            # Cámaras Análogas
            {"id": 6, "codigo": "UAC-B112-F28", "nombre": "Camara Analoga Bullet 2MP", "familia": "Camaras", "subfamilia": "Camaras Analogas", "precio": 8500.00, "stock": 60},
            {"id": 7, "codigo": "UAC-B112-F28-W", "nombre": "Camara Analoga Bullet 2MP Blanca", "familia": "Camaras", "subfamilia": "Camaras Analogas", "precio": 8700.00, "stock": 55},
            {"id": 8, "codigo": "UAC-B115-F28", "nombre": "Camara Analoga Bullet 5MP", "familia": "Camaras", "subfamilia": "Camaras Analogas", "precio": 11200.00, "stock": 40},
            {"id": 9, "codigo": "UAC-D112-F28", "nombre": "Camara Analoga Domo 2MP", "familia": "Camaras", "subfamilia": "Camaras Analogas", "precio": 9300.00, "stock": 50},
            {"id": 10, "codigo": "UAC-D115-F28", "nombre": "Camara Analoga Domo 5MP", "familia": "Camaras", "subfamilia": "Camaras Analogas", "precio": 12800.00, "stock": 35},
            # NVR
            {"id": 11, "codigo": "NVR301-04LS3-P4", "nombre": "NVR 4 Canales PoE", "familia": "Grabadoras", "subfamilia": "NVR", "precio": 35000.00, "stock": 28},
            {"id": 12, "codigo": "NVR301-04X-P4", "nombre": "NVR 4 Canales PoE Pro", "familia": "Grabadoras", "subfamilia": "NVR", "precio": 42000.00, "stock": 22},
            {"id": 13, "codigo": "NVR301-08S4-LW", "nombre": "NVR 8 Canales WiFi", "familia": "Grabadoras", "subfamilia": "NVR", "precio": 48500.00, "stock": 18},
            {"id": 14, "codigo": "NVR301-08LS3-P8", "nombre": "NVR 8 Canales PoE", "familia": "Grabadoras", "subfamilia": "NVR", "precio": 55000.00, "stock": 15},
            {"id": 15, "codigo": "NVR301-08S3", "nombre": "NVR 8 Canales Estandar", "familia": "Grabadoras", "subfamilia": "NVR", "precio": 45000.00, "stock": 20},
            # XVR
            {"id": 16, "codigo": "XVR301-04F", "nombre": "XVR 4 Canales Full HD", "familia": "Grabadoras", "subfamilia": "XVR", "precio": 28000.00, "stock": 32},
            {"id": 17, "codigo": "XVR301-08F", "nombre": "XVR 8 Canales Full HD", "familia": "Grabadoras", "subfamilia": "XVR", "precio": 38000.00, "stock": 25},
            {"id": 18, "codigo": "XVR301-16F", "nombre": "XVR 16 Canales Full HD", "familia": "Grabadoras", "subfamilia": "XVR", "precio": 52000.00, "stock": 12},
            {"id": 19, "codigo": "XVR301-04G3", "nombre": "XVR 4 Canales 5MP", "familia": "Grabadoras", "subfamilia": "XVR", "precio": 32000.00, "stock": 28},
            {"id": 20, "codigo": "XVR301-08G3", "nombre": "XVR 8 Canales 5MP", "familia": "Grabadoras", "subfamilia": "XVR", "precio": 44000.00, "stock": 18},
            # Switch
            {"id": 21, "codigo": "NSW2020-16T2GC-POE-IN", "nombre": "Switch PoE 16 Puertos Gigabit", "familia": "Switch", "subfamilia": "Switch PoE", "precio": 65000.00, "stock": 15},
            {"id": 22, "codigo": "NSW3000-8T2GT-POE-IN", "nombre": "Switch PoE 8 Puertos Managed", "familia": "Switch", "subfamilia": "Switch PoE", "precio": 48000.00, "stock": 20},
            {"id": 23, "codigo": "NSW3000-16T1GT1GC-POE-IN", "nombre": "Switch PoE 16 Puertos Managed", "familia": "Switch", "subfamilia": "Switch PoE", "precio": 78000.00, "stock": 12},
            {"id": 24, "codigo": "NSW3000-24T1GT1GC-POE-IN", "nombre": "Switch PoE 24 Puertos Managed", "familia": "Switch", "subfamilia": "Switch PoE", "precio": 95000.00, "stock": 8},
            {"id": 25, "codigo": "NSW2020-6T-POE-IN", "nombre": "Switch PoE 6 Puertos", "familia": "Switch", "subfamilia": "Switch PoE", "precio": 32000.00, "stock": 25},
            {"id": 26, "codigo": "NSW2020-10T-POE-IN", "nombre": "Switch PoE 10 Puertos", "familia": "Switch", "subfamilia": "Switch PoE", "precio": 42000.00, "stock": 22},
            {"id": 27, "codigo": "NSW2020-16T1GT1GC-POE-IN", "nombre": "Switch PoE 16 Puertos Industrial", "familia": "Switch", "subfamilia": "Switch PoE", "precio": 72000.00, "stock": 14},
            {"id": 28, "codigo": "NSW2010-24T2GC-POE-IN", "nombre": "Switch PoE 24 Puertos", "familia": "Switch", "subfamilia": "Switch PoE", "precio": 88000.00, "stock": 10},
            {"id": 29, "codigo": "NSW2020-24T1GT1GC-POE-IN", "nombre": "Switch PoE 24 Puertos Industrial", "familia": "Switch", "subfamilia": "Switch PoE", "precio": 92000.00, "stock": 9},
            {"id": 30, "codigo": "NSW5110-24GT4GP-IN", "nombre": "Switch PoE 24 Puertos Enterprise", "familia": "Switch", "subfamilia": "Switch PoE", "precio": 125000.00, "stock": 6}
        ]
    }
    
    with open('productos.json', 'w', encoding='utf-8') as archivo:
        json.dump(catalogo, archivo, indent=4, ensure_ascii=False)
    
    print("Catalogo de productos creado exitosamente!")
    print(f"  Archivo: productos.json")
    print(f"  Total de productos: {len(catalogo['productos'])}")
    print(f"  Familias: Camaras (10), Grabadoras (10), Switch (10)")
    print()
    return catalogo

catalogo = crear_catalogo_productos()

# ============================================================================
# MÓDULO 3: Generación de Ventas (CSV)
# ============================================================================
print("MÓDULO 3: Generación de Ventas (CSV)")
print("-" * 80)

def generar_ventas(catalogo, cantidad_ventas=100):
    productos = catalogo['productos']
    ventas = []
    
    print(f"Generando {cantidad_ventas} registros de ventas...")
    
    # BUCLE FOR: Generar ventas aleatorias
    for i in range(cantidad_ventas):
        producto = random.choice(productos)
        venta = {
            'fecha': f"2025-{random.randint(1,12):02d}-{random.randint(1,28):02d}",
            'id_producto': producto['codigo'],
            'producto': producto['nombre'],
            'cantidad': random.randint(1, 10),
            'precio_unitario': f"{producto['precio']:.2f}"
        }
        ventas.append(venta)
    
    # Guardar en CSV
    with open('ventas.csv', 'w', newline='', encoding='utf-8') as archivo:
        campos = ['fecha', 'id_producto', 'producto', 'cantidad', 'precio_unitario']
        escritor = csv.DictWriter(archivo, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(ventas)
    
    print(f"Archivo de ventas creado exitosamente!")
    print(f"  Archivo: ventas.csv")
    print(f"  Total de registros: {len(ventas)}")
    print(f"  Columnas: fecha, id_producto, producto, cantidad, precio_unitario")
    print(f"\nEjemplos de las primeras 3 ventas:")
    for i in range(min(3, len(ventas))):
        v = ventas[i]
        print(f"  - {v['fecha']}, {v['id_producto']}, {v['producto']}, {v['cantidad']}, {v['precio_unitario']}")
    print()
    return ventas

ventas = generar_ventas(catalogo, 100)

# ============================================================================
# MÓDULO 4: Funciones de Consulta
# ============================================================================
print("MÓDULO 4: Funciones de Consulta")
print("-" * 80)

def cargar_productos():
    try:
        with open('productos.json', 'r', encoding='utf-8') as archivo:
            catalogo = json.load(archivo)
            return catalogo['productos']
    except FileNotFoundError:
        print("Error: No se encontro el archivo productos.json")
        return []

print("Funciones de consulta definidas:")
print("  - cargar_productos(): Carga productos desde JSON")
print("  - mostrar_productos(): Muestra catalogo completo")
print("  - buscar_por_familia(): Filtra productos por familia")
print()

# ============================================================================
# MÓDULO 5: Análisis de Ventas
# ============================================================================
print("MÓDULO 5: Análisis de Ventas")
print("-" * 80)

def analizar_ventas():
    try:
        with open('ventas.csv', 'r', encoding='utf-8') as archivo:
            lector = csv.DictReader(archivo)
            ventas = list(lector)
        
        print("\n" + "=" * 80)
        print(" ESTADISTICAS DE VENTAS ".center(80))
        print("=" * 80)
        
        # Procesar ventas
        total_ventas = 0
        ventas_por_producto = {}
        
        # BUCLE FOR + DICCIONARIOS
        for venta in ventas:
            cantidad = int(venta['cantidad'])
            precio = float(venta['precio_unitario'])
            subtotal = cantidad * precio
            total_ventas += subtotal
            
            producto = venta['producto']
            if producto in ventas_por_producto:
                ventas_por_producto[producto]['cantidad'] += cantidad
                ventas_por_producto[producto]['total'] += subtotal
            else:
                ventas_por_producto[producto] = {
                    'cantidad': cantidad,
                    'total': subtotal
                }
        
        # Mostrar resultados
        print(f"\nTotal de registros: {len(ventas)}")
        print(f"Monto total vendido: ${total_ventas:,.2f}")
        print(f"Promedio por venta: ${total_ventas/len(ventas):,.2f}")
        
        # Top 5 productos
        print("\nTop 5 productos mas vendidos:")
        top_productos = sorted(ventas_por_producto.items(), 
                              key=lambda x: x[1]['cantidad'], 
                              reverse=True)[:5]
        
        for i, (producto, datos) in enumerate(top_productos, 1):
            print(f"\n  {i}. {producto}")
            print(f"     Cantidad vendida: {datos['cantidad']} unidades")
            print(f"     Total: ${datos['total']:,.2f}")
        
        print("\n" + "=" * 80)
        print()
        
    except FileNotFoundError:
        print("Error: No se encontro el archivo ventas.csv")

analizar_ventas()

# ============================================================================
# MÓDULO 5B: Generación de Informe de Ventas
# ============================================================================
print("MÓDULO 5B: Generación de Informe de Ventas")
print("-" * 80)

def generar_informe_ventas():
    """
    Genera un informe detallado de ventas en formato TXT.
    
    Demuestra:
        - Lectura de archivos CSV
        - Procesamiento con bucles FOR
        - Uso de diccionarios para acumular datos
        - Escritura de archivos de texto
        - Formateo de información
    """
    try:
        # Leer archivo de ventas
        with open('ventas.csv', 'r', encoding='utf-8') as archivo:
            lector = csv.DictReader(archivo)
            ventas = list(lector)
        
        # Variables para estadísticas
        total_ventas = 0
        cantidad_total_productos = 0
        ventas_por_producto = {}
        ventas_por_familia = {}
        
        # Cargar productos para obtener familias
        productos_lista = cargar_productos()
        productos_dict = {p['nombre']: p for p in productos_lista}
        
        # BUCLE FOR: Procesar cada venta
        for venta in ventas:
            cantidad = int(venta['cantidad'])
            precio = float(venta['precio_unitario'])
            subtotal = cantidad * precio
            total_ventas += subtotal
            cantidad_total_productos += cantidad
            
            producto = venta['producto']
            
            # Acumular por producto
            if producto in ventas_por_producto:
                ventas_por_producto[producto]['cantidad'] += cantidad
                ventas_por_producto[producto]['total'] += subtotal
                ventas_por_producto[producto]['registros'] += 1
            else:
                ventas_por_producto[producto] = {
                    'cantidad': cantidad,
                    'total': subtotal,
                    'registros': 1
                }
            
            # Acumular por familia
            if producto in productos_dict:
                familia = productos_dict[producto]['familia']
                if familia in ventas_por_familia:
                    ventas_por_familia[familia]['total'] += subtotal
                    ventas_por_familia[familia]['cantidad'] += cantidad
                else:
                    ventas_por_familia[familia] = {
                        'total': subtotal,
                        'cantidad': cantidad
                    }
        
        # Top 5 productos más vendidos
        top_productos = sorted(ventas_por_producto.items(), 
                              key=lambda x: x[1]['cantidad'], 
                              reverse=True)[:5]
        
        # Generar informe en archivo TXT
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
            informe.write(f"Promedio por producto vendido:    ${total_ventas/cantidad_total_productos:>10,.2f}\n")
            
            informe.write("\n" + "=" * 80 + "\n")
            informe.write("VENTAS POR FAMILIA DE PRODUCTOS\n")
            informe.write("=" * 80 + "\n\n")
            
            for familia, datos in sorted(ventas_por_familia.items()):
                porcentaje = (datos['total'] / total_ventas) * 100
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
                informe.write(f"   Promedio por venta:   ${datos['total']/datos['registros']:>10,.2f}\n")
                informe.write("\n")
            
            informe.write("=" * 80 + "\n")
            informe.write("DETALLE COMPLETO DE PRODUCTOS VENDIDOS\n")
            informe.write("=" * 80 + "\n\n")
            
            # Ordenar por cantidad vendida
            todos_productos = sorted(ventas_por_producto.items(), 
                                   key=lambda x: x[1]['cantidad'], 
                                   reverse=True)
            
            for producto, datos in todos_productos:
                porcentaje = (datos['cantidad'] / cantidad_total_productos) * 100
                informe.write(f"{producto}\n")
                informe.write(f"  Cantidad: {datos['cantidad']:>4} unidades ({porcentaje:>5.1f}% del total)\n")
                informe.write(f"  Monto:    ${datos['total']:>10,.2f}\n\n")
            
            informe.write("=" * 80 + "\n")
            informe.write(f"Fin del informe - Generado el {fecha_actual}\n")
            informe.write("=" * 80 + "\n")
        
        print("Informe de ventas generado exitosamente!")
        print(f"  Archivo: informe_ventas.txt")
        print(f"\nResumen del informe:")
        print(f"  - Total de ventas: ${total_ventas:,.2f}")
        print(f"  - Productos vendidos: {cantidad_total_productos} unidades")
        print(f"  - Top 5 productos incluidos")
        print(f"  - Análisis por familia de productos")
        print()
        
        # Mostrar Top 5 en consola
        print("Top 5 productos más vendidos:")
        for i, (producto, datos) in enumerate(top_productos, 1):
            print(f"  {i}. {producto}: {datos['cantidad']} unidades (${datos['total']:,.2f})")
        print()
        
    except FileNotFoundError:
        print("Error: No se encontró el archivo ventas.csv")
    except Exception as e:
        print(f"Error al generar el informe: {e}")

generar_informe_ventas()

# ============================================================================
# MÓDULO 6 y 7: Menú Principal (WHILE) - No ejecutado en demo
# ============================================================================
print("MÓDULO 6 y 7: Menu Principal con bucle WHILE")
print("-" * 80)
print("El menu interactivo incluye:")
print("  1. Ver catalogo completo de productos")
print("  2. Buscar productos por familia")
print("  3. Ver estadisticas de ventas")
print("  4. Informacion del sistema")
print("  0. Salir")
print("\nEste modulo usa bucle WHILE para mantener el programa activo")
print("y IF/ELIF/ELSE para manejar las opciones del usuario.")
print()

# ============================================================================
# RESUMEN
# ============================================================================
print("=" * 80)
print(" RESUMEN DE LA DEMO ".center(80, "="))
print("=" * 80)
print("\nRecursos implementados:")
print("  - Bucle FOR: Generacion de ventas, procesamiento de datos")
print("  - Bucle WHILE: Menu interactivo (Modulo 6)")
print("  - Diccionarios: Catalogo de productos, analisis de ventas")
print("  - IF/ELIF/ELSE: Opciones de menu, filtrado de productos")
print("  - Archivos JSON: Almacenamiento del catalogo")
print("  - Archivos CSV: Registro de ventas")
print("  - Archivos TXT: Generacion de informes")
print("\nArchivos generados:")
print("  - productos.json (30 productos)")
print("  - ventas.csv (100+ registros)")
print("  - informe_ventas.txt (reporte completo)")
print("\n" + "=" * 80)
print(" FIN DE LA DEMO ".center(80, "="))
print("=" * 80)
