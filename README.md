# Sistema de eCommerce - Seguridad Electrónica 🔒

Trabajo final para la materia **Taller de Programación I** de la Universidad Nacional de Hurlingham (UNaHur).

## Autores
- Longo Nahuel
- Drutman Diego  
- Isaac Alvaro Francisco CAYO
- Pablo Matías CAYO
- Daniel Alejandro Hernández Zambrano

**Fecha de entrega:** Octubre 2025

---

## ¿Qué es este proyecto?

Es un sistema de comercio electrónico para una tienda de seguridad electrónica. El programa permite gestionar un catálogo de productos (cámaras, grabadoras y switches) y analizar las ventas realizadas.

Lo desarrollamos en Python usando Jupyter Notebook para poder explicar cada parte del código durante la defensa del proyecto.

## Características principales

El sistema incluye:

- **Catálogo de productos**: 30 productos divididos en 3 familias
  - 10 Cámaras (IP y Análogas)
  - 10 Grabadoras (NVR y XVR)
  - 10 Switch PoE

- **Generación automática de ventas**: Crea 100+ registros de ventas aleatorias para poder analizar datos

- **Consultas interactivas**: 
  - Ver catálogo completo
  - Filtrar por familia de productos
  - Ver estadísticas de ventas

- **Persistencia de datos**: Los productos se guardan en JSON y las ventas en CSV

## Requisitos de la materia

El proyecto cumple con todos los requisitos pedidos por la cátedra:

✅ Uso de bucles `for`  
✅ Uso de bucles `while`  
✅ Diccionarios  
✅ Condicionales `if/elif/else`  
✅ Manejo de archivos (JSON y CSV)  
✅ Funciones modulares  
✅ Comentarios y documentación

## Cómo usar el programa

### 1. Requisitos previos
- Python 3.x instalado
- Jupyter Notebook o VS Code con soporte para notebooks

### 2. Ejecutar el proyecto

Abrí el archivo `proyecto.ipynb` y ejecutá las celdas en orden:

1. **Módulo 1**: Importa las librerías necesarias
2. **Módulo 2**: Crea el catálogo de productos (productos.json)
3. **Módulo 3**: Genera el archivo de ventas (ventas.csv)
4. **Módulos 4-6**: Definen las funciones del sistema
5. **Módulo 7**: Ejecuta el programa principal

### 3. Menú interactivo

Una vez que ejecutes el Módulo 7, vas a ver un menú con estas opciones:

```
1. Ver catálogo completo de productos
2. Buscar productos por familia
3. Ver estadísticas de ventas
4. Información del sistema
0. Salir
```

Simplemente ingresá el número de la opción que querés usar.

## Estructura del proyecto

```
proyecto_UnaHur_Taller_de_programacion_I/
│
├── proyecto.ipynb          # Notebook principal con todo el código
├── requirements.txt        # Dependencias (si es necesario)
├── productos.json          # Se genera al ejecutar el Módulo 2
└── ventas.csv             # Se genera al ejecutar el Módulo 3
```

## Detalles técnicos

### Archivos generados

**productos.json**  
Contiene el catálogo completo con esta estructura:
```json
{
  "productos": [
    {
      "id": 1,
      "codigo": "IPC-B132-AF28-DL-ECO",
      "nombre": "Cámara IP Bullet 2MP",
      "familia": "Cámaras",
      "subfamilia": "Cámaras IP",
      "precio": 15500.00,
      "stock": 45
    },
    ...
  ]
}
```

**ventas.csv**  
Registros de ventas en formato CSV:
```
fecha,id_producto,producto,cantidad,precio_unitario
2025-10-01,IPC-B132-AF28-DL-ECO,Cámara IP Bullet 2MP,5,15500.00
```

## Conceptos aplicados

Durante el desarrollo del proyecto aplicamos varios conceptos que vimos en la materia:

- **Programación modular**: Cada funcionalidad está en su propia función
- **Estructuras de datos**: Usamos diccionarios para organizar la información
- **Manejo de archivos**: Guardamos y leemos datos de JSON y CSV
- **Control de flujo**: Bucles y condicionales para la lógica del programa
- **Manejo de excepciones**: Try/except para prevenir errores

## Notas para la defensa

Si tenés que defender este proyecto, acá van algunos puntos importantes:

1. El **bucle while** está en el menú principal para mantener el programa activo hasta que el usuario elija salir

2. Los **bucles for** los usamos para:
   - Generar las 100 ventas aleatorias
   - Mostrar todos los productos
   - Filtrar productos por familia
   - Procesar las estadísticas

3. Los **diccionarios** son fundamentales para:
   - Almacenar la estructura de productos
   - Acumular datos en el análisis de ventas

4. Los **if/elif/else** se usan para:
   - Manejar las opciones del menú
   - Filtrar productos por familia

## Problemas conocidos

- Si ejecutás el Módulo 7 sin haber ejecutado los módulos anteriores, el programa te va a avisar que faltan los archivos
- El archivo de ventas genera fechas aleatorias del 2025, si querés otro año tenés que modificar la línea correspondiente en el Módulo 3

## Posibles mejoras futuras

Ideas que se podrían implementar:
- Agregar búsqueda por precio
- Implementar un carrito de compras
- Generar reportes en PDF
- Agregar una interfaz gráfica

## Contacto

Si tenés alguna duda o sugerencia sobre el proyecto, podés contactarnos por el campus virtual de la UNaHur.

---

**Universidad Nacional de Hurlingham**  
Taller de Programación I - 2025
