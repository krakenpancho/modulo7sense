from django.test import TestCase
from .models import Cliente, Cuenta, Transaccion

class WalletTestCase(TestCase):
    def setUp(self):
        self.cliente = Cliente.objects.create(nombre="Usuario Prueba", email="prueba@ejemplo.com", telefono="111222333")
        self.cuenta = Cuenta.objects.create(cliente=self.cliente, saldo=1000.00)
    
    def test_creacion_cliente(self):
        self.assertEqual(Cliente.objects.count(), 1)
        self.assertEqual(self.cliente.nombre, "Usuario Prueba")

    def test_creacion_cuenta(self):
        self.assertEqual(Cuenta.objects.count(), 1)
        self.assertEqual(self.cuenta.saldo, 1000.00)

    def test_creacion_transaccion(self):
        Transaccion.objects.create(cuenta=self.cuenta, monto=250.00, tipo="Retiro")
        self.assertEqual(Transaccion.objects.count(), 1)
        self.assertEqual(Transaccion.objects.first().tipo, "Retiro")
