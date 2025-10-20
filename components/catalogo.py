# -*- coding: utf-8 -*-
import json
from typing import List, Dict, Any

CATALOGO_FILE = "productos.json"

def crear_catalogo_productos() -> Dict[str, List[Dict[str, Any]]]:
    """Crea un catálogo con 30 productos y lo guarda en productos.json."""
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
    with open(CATALOGO_FILE, 'w', encoding='utf-8') as archivo:
        json.dump(catalogo, archivo, indent=4, ensure_ascii=False)
    return catalogo

def cargar_productos() -> List[Dict[str, Any]]:
    """Retorna la lista de productos desde productos.json."""
    with open(CATALOGO_FILE, 'r', encoding='utf-8') as archivo:
        return json.load(archivo)['productos']
