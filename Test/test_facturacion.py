import unittest
from datetime import date
from decimal import Decimal
from Modelo.cliente import Cliente
from Modelo.factura import Factura
from Modelo.control_plagas import ControlPlagas
from Modelo.control_fertilizantes import ControlFertilizantes
from Modelo.antibiotico import Antibiotico


class TestFacturacion(unittest.TestCase):
    def setUp(self):
        self.fecha = date(2026, 11, 30)
        self.plaga = ControlPlagas('Control A', 25000, 'ICA-001', 15, 7)
        self.fertilizante = ControlFertilizantes('Fertilizante B', 40000, 'ICA-002', 30, self.fecha)
        self.antibiotico = Antibiotico('Producto C', 35000, 500, 'caprinos')
        self.cliente = Cliente('Cliente de prueba', '10001')

    def test_total_factura_mixta(self):
        factura = Factura(self.fecha, [self.plaga, self.fertilizante, self.antibiotico])
        self.assertEqual(factura.valor_total, Decimal('100000'))
        self.assertEqual(factura.fecha, self.fecha)
        self.assertEqual(len(factura.productos), 3)

    def test_total_decimal(self):
        a = Antibiotico('A', '0.10', 500, 'bovinos')
        b = Antibiotico('B', '0.20', 500, 'porcinos')
        self.assertEqual(Factura(self.fecha, [a, b]).valor_total, Decimal('0.30'))

    def test_composicion_independiente(self):
        productos = [self.plaga, self.antibiotico]
        f1 = Factura(self.fecha, productos)
        f2 = Factura(self.fecha, productos)
        productos.clear()
        self.assertEqual(len(f1.productos), 2)
        self.assertEqual(f1.productos[0], self.plaga)
        self.assertIsNot(f1.productos[0], self.plaga)
        self.assertIsNot(f1.productos[0], f2.productos[0])

    def test_factura_vacia(self):
        for productos in ([], None, 'producto'):
            with self.subTest(productos=productos), self.assertRaises(ValueError):
                Factura(self.fecha, productos)

    def test_producto_no_permitido(self):
        with self.assertRaises(ValueError):
            Factura(self.fecha, [self.plaga, 'otro'])

    def test_fecha_factura_obligatoria(self):
        for fecha in (None, '2026-11-30'):
            with self.subTest(fecha=fecha), self.assertRaises(ValueError):
                Factura(fecha, [self.plaga])

    def test_cliente_atributos(self):
        self.assertEqual(self.cliente.nombre, 'Cliente de prueba')
        self.assertEqual(self.cliente.cedula, '10001')
        self.assertEqual(self.cliente.facturas, ())

    def test_cliente_datos_obligatorios(self):
        for nombre, cedula in (('', '1'), ('Cliente', ''), (None, '1'), ('Cliente', None)):
            with self.subTest(nombre=nombre, cedula=cedula), self.assertRaises(ValueError):
                Cliente(nombre, cedula)

    def test_cliente_varias_facturas(self):
        f1 = self.cliente.comprar(self.fecha, [self.plaga, self.fertilizante])
        f2 = self.cliente.comprar(self.fecha, [self.antibiotico])
        self.assertEqual(self.cliente.facturas, (f1, f2))
        self.assertIs(self.cliente.facturas[0], f1)
        self.assertEqual(f1.valor_total, 65000)
        self.assertEqual(f2.valor_total, 35000)

    def test_compra_invalida_no_modifica_historial(self):
        with self.assertRaises(ValueError):
            self.cliente.comprar(self.fecha, [])
        self.assertEqual(len(self.cliente.facturas), 0)

    def test_historial_independiente(self):
        otro = Cliente('Otro cliente', '10002')
        self.cliente.comprar(self.fecha, [self.plaga])
        self.assertEqual(otro.facturas, ())
