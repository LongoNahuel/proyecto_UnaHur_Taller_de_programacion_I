# Gestión de eCommerce de seguridad electrónica

Programa de consola en Python que administra el catálogo de una tienda de seguridad electrónica (cámaras, grabadoras y switches PoE), simula ventas y genera reportes.

Trabajo práctico de **Taller de Programación I**, Universidad Nacional de Hurlingham (UNAHUR), octubre de 2025.

## Funciones

- Catálogo de 30 productos en 3 familias, guardado en JSON
- Generación de 120 ventas aleatorias, guardadas en CSV
- Estadísticas: facturación total, producto más vendido y top 5
- Reportes en TXT y CSV
- Menú interactivo para consultar catálogo y ventas

## Uso

Requiere Python 3. El programa usa solo la biblioteca estándar.

```bash
git clone https://github.com/LongoNahuel/proyecto_UnaHur_Taller_de_programacion_I.git
cd proyecto_UnaHur_Taller_de_programacion_I

python main.py              # genera los datos y los reportes
python -m components.menu   # abre el menú interactivo
```

Ejecutá primero `main.py`, porque el menú lee los archivos que genera. Cada ejecución crea ventas nuevas. Para buscar por familia, escribí `Camaras` (sin tilde), `Grabadoras` o `Switch`.

## Estructura

```
├── main.py            # Genera catálogo, ventas y reportes
├── components/
│   ├── catalogo.py    # Catálogo de productos (JSON)
│   ├── ventas.py      # Generación y carga de ventas (CSV)
│   ├── analisis.py    # Cálculos y estadísticas
│   ├── reportes.py    # Reportes TXT y CSV
│   └── menu.py        # Menú interactivo
└── requirements.txt
```

## Autores

- Nahuel Longo
- Diego Drutman
- Isaac Alvaro Francisco Cayo
- Pablo Matías Cayo
- Daniel Alejandro Hernández Zambrano
