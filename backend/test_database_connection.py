"""
Script para probar la conexión a PostgreSQL y verificar modelos
"""

import os
import sys
import django

# Configurar Django
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'vitalcare.settings')
django.setup()

from django.db import connection
from apps.historia_clinica.models import Paciente, ProfesionalSalud, Encuentro
from apps.monitoring.models import DispositivoWearable, DatosWearable
from apps.admin_manager.models import UsuarioSistema, Administrador
from apps.alerts.models import AlertaAutomatica


def test_connection():
    """Probar conexión a la base de datos"""
    print("=" * 60)
    print("PROBANDO CONEXIÓN A POSTGRESQL")
    print("=" * 60)
    
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT version();")
            db_version = cursor.fetchone()
            print(f"✓ Conexión exitosa a PostgreSQL")
            print(f"  Versión: {db_version[0]}")
            
            cursor.execute("SELECT current_database();")
            db_name = cursor.fetchone()
            print(f"  Base de datos: {db_name[0]}")
            
            cursor.execute("SHOW search_path;")
            search_path = cursor.fetchone()
            print(f"  Search path: {search_path[0]}")
            
    except Exception as e:
        print(f"✗ Error de conexión: {e}")
        return False
    
    return True


def test_models():
    """Probar acceso a modelos"""
    print("\n" + "=" * 60)
    print("PROBANDO MODELOS DJANGO")
    print("=" * 60)
    
    models_to_test = [
        ("Paciente", Paciente),
        ("ProfesionalSalud", ProfesionalSalud),
        ("Encuentro", Encuentro),
        ("DispositivoWearable", DispositivoWearable),
        ("DatosWearable", DatosWearable),
        ("UsuarioSistema", UsuarioSistema),
        ("Administrador", Administrador),
        ("AlertaAutomatica", AlertaAutomatica),
    ]
    
    results = []
    
    for model_name, model_class in models_to_test:
        try:
            count = model_class.objects.count()
            print(f"✓ {model_name}: {count} registros")
            results.append(True)
        except Exception as e:
            print(f"✗ {model_name}: Error - {str(e)[:50]}...")
            results.append(False)
    
    return all(results)


def show_summary():
    """Mostrar resumen de configuración"""
    print("\n" + "=" * 60)
    print("RESUMEN DE CONFIGURACIÓN")
    print("=" * 60)
    
    from django.conf import settings
    db_config = settings.DATABASES['default']
    
    print(f"Base de datos: {db_config['NAME']}")
    print(f"Usuario: {db_config['USER']}")
    print(f"Host: {db_config['HOST']}:{db_config['PORT']}")
    print(f"Motor: {db_config['ENGINE']}")
    
    print(f"\nApps instaladas (VitalCare):")
    for app in settings.INSTALLED_APPS:
        if app.startswith('apps.'):
            print(f"  - {app}")


if __name__ == "__main__":
    print("\n🏥 VITALCARE - TEST DE CONFIGURACIÓN POSTGRESQL\n")
    
    connection_ok = test_connection()
    
    if connection_ok:
        models_ok = test_models()
        show_summary()
        
        print("\n" + "=" * 60)
        if models_ok:
            print("✓ TODAS LAS PRUEBAS PASARON EXITOSAMENTE")
        else:
            print("⚠ ALGUNAS PRUEBAS FALLARON - Verificar tablas en PostgreSQL")
        print("=" * 60 + "\n")
    else:
        print("\n✗ No se pudo conectar a PostgreSQL")
        print("Verificar:")
        print("  1. PostgreSQL está corriendo")
        print("  2. Credenciales en archivo .env")
        print("  3. Base de datos 'db_VitalCare' existe\n")
