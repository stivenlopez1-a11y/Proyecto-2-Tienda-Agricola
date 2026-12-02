import unittest
from datetime import date
from decimal import Decimal
from Modelo.producto import Producto
from Modelo.producto_control import ProductoControl
from Modelo.control_plagas import ControlPlagas
from Modelo.control_fertilizantes import ControlFertilizantes
from Modelo.antibiotico import Antibiotico


class TestProductos(unittest.TestCase):
    def test_herencia_plagas(self):
        p = ControlPlagas('Control A', 25000, 'ICA-001', 15, 7)
        self.assertIsInstance(p, ProductoControl)
        self.assertIsInstance(p, Producto)
        self.assertEqual((p.nombre, p.precio, p.registro_ica, p.frecuencia_aplicacion, p.periodo_carencia),
                         ('Control A', Decimal('25000'), 'ICA-001', 15, 7))
        self.assertEqual(p.categoria(), 'Control de plagas')

    def test_herencia_fertilizante(self):
        f = ControlFertilizantes('Fertilizante B', 40000, 'ICA-002', 30, date(2026, 11, 1))
        self.assertIsInstance(f, ProductoControl)
        self.assertIsInstance(f, Producto)
        self.assertEqual((f.nombre, f.precio, f.registro_ica, f.frecuencia_aplicacion, f.fecha_ultima_aplicacion),
                         ('Fertilizante B', Decimal('40000'), 'ICA-002', 30, date(2026, 11, 1)))
        self.assertEqual(f.categoria(), 'Control de fertilizantes')

    def test_antibiotico_no_es_producto_control(self):
        a = Antibiotico('Producto C', 35000, 500, 'Bovinos')
        self.assertIsInstance(a, Producto)
        self.assertNotIsInstance(a, ProductoControl)
        self.assertEqual((a.nombre, a.precio, a.dosis, a.tipo_animal),
                         ('Producto C', Decimal('35000'), Decimal('500'), 'bovinos'))
        self.assertEqual(a.categoria(), 'Antibiótico')

    def test_dosis_limites(self):
        for dosis in (400, 500, 600):
            with self.subTest(dosis=dosis):
                self.assertEqual(Antibiotico('C', 35000, dosis, 'bovinos').dosis, dosis)

    def test_dosis_invalidas(self):
        for dosis in (399, 601, None, 'abc', 'NaN', True):
            with self.subTest(dosis=dosis), self.assertRaises(ValueError):
                Antibiotico('C', 35000, dosis, 'bovinos')

    def test_tipos_animales(self):
        for tipo in ('Bovinos', 'caprinos', 'porcinos'):
            with self.subTest(tipo=tipo):
                self.assertEqual(Antibiotico('C', 35000, 500, tipo).tipo_animal, tipo.lower())

    def test_tipo_animal_invalido(self):
        for tipo in ('aves', '', None):
            with self.subTest(tipo=tipo), self.assertRaises(ValueError):
                Antibiotico('C', 35000, 500, tipo)

    def test_nombre_obligatorio(self):
        for nombre in ('', '  ', None):
            with self.subTest(nombre=nombre), self.assertRaises(ValueError):
                ControlPlagas(nombre, 25000, 'ICA-001', 15, 7)

    def test_precio_invalido(self):
        for precio in (0, -1, None, 'NaN', 'Infinity', True):
            with self.subTest(precio=precio), self.assertRaises(ValueError):
                ControlPlagas('A', precio, 'ICA-001', 15, 7)

    def test_ica_obligatorio(self):
        for ica in ('', None):
            with self.subTest(ica=ica), self.assertRaises(ValueError):
                ControlPlagas('A', 25000, ica, 15, 7)

    def test_frecuencia_invalida(self):
        for frecuencia in (0, -1, 2.5, None, True):
            with self.subTest(frecuencia=frecuencia), self.assertRaises(ValueError):
                ControlPlagas('A', 25000, 'ICA-001', frecuencia, 7)

    def test_carencia_invalida(self):
        for carencia in (-1, None, 1.5):
            with self.subTest(carencia=carencia), self.assertRaises(ValueError):
                ControlPlagas('A', 25000, 'ICA-001', 15, carencia)
        self.assertEqual(ControlPlagas('A', 25000, 'ICA-001', 15, 0).periodo_carencia, 0)

    def test_fecha_aplicacion_obligatoria(self):
        for fecha in (None, '2026-11-01'):
            with self.subTest(fecha=fecha), self.assertRaises(ValueError):
                ControlFertilizantes('B', 40000, 'ICA-002', 30, fecha)

    def test_atributos_faltantes(self):
        for clase, argumentos in ((ControlPlagas, ('A', 25000, 'ICA-001', 15)),
                                   (ControlFertilizantes, ('B', 40000, 'ICA-002', 30)),
                                   (Antibiotico, ('C', 35000, 500))):
            with self.subTest(clase=clase), self.assertRaises(TypeError):
                clase(*argumentos)

    def test_clases_abstractas(self):
        with self.assertRaises(TypeError):
            Producto('A', 25000)
        with self.assertRaises(TypeError):
            ProductoControl('A', 25000, 'ICA-001', 15)
