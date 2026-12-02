# Proyecto 2 - Parte 1: Herencia y relaciones

**Sistema de facturación para una tienda agrícola**  
Brahian Stiven López Tafur y Leonardo Monsalve  
Universidad Tecnológica de Pereira

## Requisitos y ejecución

Python 3.10 o posterior. No requiere instalar bibliotecas externas para ejecutar el modelo, la demostración ni las pruebas. Se comprobó con Python 3.13.

Abra la carpeta raíz del proyecto en VS Code. Desde la terminal (en Windows puede reemplazar `python` por `py`):

```bash
python demo.py
python -m unittest discover -s Test -v
python demo.py --debug
```

La demostración registra dos facturas para un cliente ficticio. La primera contiene tres productos y totaliza 100000; la segunda contiene un producto y totaliza 40000. El resultado esperado de las pruebas es `Ran 26 tests` y `OK`.

## Arquitectura

- `Modelo/`: paquete (namespace) con un módulo por clase, más un módulo auxiliar de validaciones.
- `Test/`: paquete de pruebas unitarias con `unittest` (15 pruebas de productos y 11 de facturación).
- `demo.py`: ejemplo de ejecución y punto de interrupción para inspeccionar el modelo.
- `diagramas/`: diagramas UML en PNG y SVG, y fuentes Graphviz DOT editables.
- `evidencias/`: capturas reales de la terminal de pruebas y de dos sesiones del depurador Pdb, más el registro de pruebas.
- `Informe_Evidencias.pdf`: documento de entrega con los diagramas y capturas.

## Diseño y decisiones

`Producto` es una clase abstracta que concentra nombre y precio. `ProductoControl` hereda estos datos e incorpora registro ICA y frecuencia en días; sus subclases son `ControlPlagas` y `ControlFertilizantes`. `Antibiotico` hereda directamente de `Producto`.

`Cliente.comprar()` crea una `Factura` y la agrega a su historial. Cada factura contiene una o más instancias propias de los productos comprados, obtenidas mediante copia; el total se calcula con `Decimal` y no se suministra manualmente. El historial comienza vacío. Una factura puede construirse de forma independiente para pruebas, aunque la operación de compra siempre la asocia a un cliente. Las fechas usan `datetime.date`, la cédula y el registro ICA son cadenas y los precios deben ser positivos. Se adoptó la validación de frecuencia positiva y carencia no negativa.

Se conservó literalmente la restricción académica de dosis de 400 a 600 kg, incluidos los extremos, y los tres tipos de animal enumerados en el taller: bovinos, caprinos y porcinos. Son datos ficticios y reglas del ejercicio de programación; no son recomendaciones agrícolas ni veterinarias. No se implementan interfaz gráfica, base de datos ni inventario porque no se solicitan en esta parte del proyecto.

## Reproducir la depuración

Al ejecutar `python demo.py --debug`, Pdb se detiene en `breakpoint()`. Escriba los siguientes comandos uno a uno:

```text
p len(cliente.facturas)
p len(factura1.productos)
pp [(type(p).__name__, p.nombre, p.precio) for p in factura1.productos]
p factura1.valor_total
p factura2.valor_total
p cliente.facturas[0] is factura1
p factura1.productos[1] is factura2.productos[0]
p [c.__name__ for c in type(plaga).__mro__]
p [c.__name__ for c in type(fertilizante).__mro__]
p [c.__name__ for c in type(antibiotico).__mro__]
pp vars(plaga)
pp vars(fertilizante)
pp vars(antibiotico)
c
```

La composición se comprueba observando tres instancias dentro de `factura1` y una dentro de `factura2`. La comparación entre las copias de fertilizante de ambas facturas es `False`, porque no comparten la misma instancia. La herencia se observa en `__mro__` y en los atributos de cada objeto.

Como alternativa, en VS Code con la extensión Python instalada, abra `demo.py`, coloque un breakpoint en la línea del `if depurar:` (después de crear las dos facturas), seleccione la configuración «Depurar facturación» y presione F5. Expanda `cliente`, `factura1`, `factura2`, `plaga`, `fertilizante` y `antibiotico` en Variables.

## Publicar en GitHub (paso pendiente)

Cree un repositorio vacío en su cuenta de GitHub. Puede cargar los archivos de esta carpeta desde «Add file / Upload files», o ejecutar estos comandos desde la carpeta raíz tras instalar Git:

```bash
git init
git add .
git commit -m "Proyecto 2: herencia y relaciones"
git branch -M main
git remote add origin URL_DE_SU_REPOSITORIO
git push -u origin main
```

Sustituya `URL_DE_SU_REPOSITORIO` por el enlace real. Comparta el enlace con el docente y verifique que tenga acceso. El repositorio no ha sido publicado desde este entorno.
