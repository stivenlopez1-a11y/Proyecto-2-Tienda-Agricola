from datetime import date
from Modelo.cliente import Cliente
from Modelo.control_plagas import ControlPlagas
from Modelo.control_fertilizantes import ControlFertilizantes
from Modelo.antibiotico import Antibiotico


def main(depurar=False):
    # Datos ficticios para comprobar el modelo, no indicaciones veterinarias.
    cliente = Cliente('Cliente de prueba', '10001')
    plaga = ControlPlagas('Control A', 25000, 'ICA-001', 15, 7)
    fertilizante = ControlFertilizantes('Fertilizante B', 40000, 'ICA-002', 30, date(2026, 11, 1))
    antibiotico = Antibiotico('Producto C', 35000, 500, 'bovinos')
    factura1 = cliente.comprar(date(2026, 11, 29), [plaga, fertilizante, antibiotico])
    factura2 = cliente.comprar(date(2026, 11, 30), [fertilizante])
    if depurar:
        breakpoint()  # Inspeccionar cliente, facturas, productos y herencia.
    print(f'Cliente: {cliente.nombre} | Cédula: {cliente.cedula}')
    for factura in cliente.facturas:
        print(f'\nFactura: {factura.fecha}')
        for producto in factura.productos:
            print(f'  {producto.categoria()}: {producto.nombre} - ${producto.precio:,.2f}')
        print(f'Total: ${factura.valor_total:,.2f}')


if __name__ == '__main__':
    import sys
    main('--debug' in sys.argv)
