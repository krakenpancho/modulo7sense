import os
import django

# Configurar el entorno de Django para scripting stand-alone
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'websolutions_platform.settings')
django.setup()

from gestion.models import Cliente, Cuenta, Transaccion
from django.db import connection

def run_demo():
    print("--- 1. Creación de Datos con ORM ---")
    c1, _ = Cliente.objects.get_or_create(nombre="Ana García", email="ana@example.com", telefono="123456789")
    c2, _ = Cliente.objects.get_or_create(nombre="Luis Pérez", email="luis@example.com", telefono="987654321")
    
    cta1, _ = Cuenta.objects.get_or_create(cliente=c1, defaults={'saldo': 1500.50})
    cta2, _ = Cuenta.objects.get_or_create(cliente=c2, defaults={'saldo': 300.00})

    Transaccion.objects.create(cuenta=cta1, monto=500.00, tipo="Depósito")
    Transaccion.objects.create(cuenta=cta2, monto=150.00, tipo="Retiro")
    
    print("Datos sembrados exitosamente.\n")

    print("--- 2. Lectura y Filtrado Avanzado ORM ---")
    clientes_a = Cliente.objects.filter(nombre__istartswith='A')
    for c in clientes_a:
        print(f"Cliente con 'A': {c.nombre} - {c.email}")
        
    print("\n--- 3. Consulta Personalizada con raw() ---")
    consulta = "SELECT * FROM gestion_cliente WHERE telefono IS NOT NULL"
    clientes_con_tel = Cliente.objects.raw(consulta)
    for c in clientes_con_tel:
        print(f"Posee teléfono: {c.nombre} ({c.telefono})")
        
    print("\n--- 4. Consulta Directa con Cursores de base de datos ---")
    with connection.cursor() as cursor:
        cursor.execute("SELECT COUNT(*) FROM gestion_transaccion")
        resultado = cursor.fetchone()
        print(f"Total de transacciones registradas (Vía SQL Nativo): {resultado[0]}\n")

if __name__ == '__main__':
    run_demo()
