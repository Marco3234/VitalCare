# Guía de Inicio Rápido - VitalCare PostgreSQL

## 📋 Requisitos Previos

- PostgreSQL instalado y corriendo
- Python 3.8+
- Base de datos `db_VitalCare` creada con los esquemas:
  - `historia_clinica`
  - `vitalcare_monitoreo`
  - `vitalcare_administracion`

## 🚀 Pasos de Configuración

### 1. Instalar Dependencias

```bash
cd backend
pip install -r requirements.txt
```

### 2. Configurar Variables de Entorno

Crea un archivo `.env` en la carpeta `backend/`:

```bash
cp .env.example .env
```

Edita `.env` con tus credenciales reales:

```env
DB_NAME=db_VitalCare
DB_USER=postgres
DB_PASSWORD=TU_PASSWORD_AQUI
DB_HOST=localhost
DB_PORT=5432
```

### 3. Verificar Conexión

Ejecuta el script de prueba:

```bash
python test_database_connection.py
```

Si todo está correcto, verás:
```
✓ Conexión exitosa a PostgreSQL
✓ Paciente: X registros
✓ DispositivoWearable: X registros
...
✓ TODAS LAS PRUEBAS PASARON EXITOSAMENTE
```

### 4. Crear Superusuario (Django Admin)

```bash
python manage.py createsuperuser
```

### 5. Iniciar Servidor

```bash
python manage.py runserver
```

## 📡 Endpoints API Disponibles

Una vez el servidor esté corriendo, puedes acceder a:

### Django Admin
- `http://localhost:8000/admin/`

### Browsable API (Django REST Framework)
- Historia Clínica: `http://localhost:8000/api/historia-clinica/`
- Monitoreo: `http://localhost:8000/api/monitoring/`
- Administración: `http://localhost:8000/api/admin/`
- Alertas: `http://localhost:8000/api/alerts/`

## 🔍 Ejemplos de Uso de la API

### Listar Pacientes
```bash
curl http://localhost:8000/api/historia-clinica/pacientes/
```

### Obtener Datos en Tiempo Real
```bash
curl http://localhost:8000/api/monitoring/datos/tiempo_real/
```

### Ver Alertas Críticas Pendientes
```bash
curl http://localhost:8000/api/alerts/alertas/criticas_pendientes/
```

### Filtrar Datos por Paciente
```bash
curl "http://localhost:8000/api/monitoring/datos/?paciente_id=1"
```

## 🗂️ Estructura de Modelos

### Historia Clínica (`historia_clinica`)
- `Paciente` - Información de pacientes
- `ProfesionalSalud` - Médicos y especialistas
- `Encuentro` - Consultas médicas

### Monitoreo (`vitalcare_monitoreo`)
- `DispositivoWearable` - Dispositivos asignados
- `DatosWearable` - Datos biométricos en tiempo real
- `AlertaAutomatica` - Alertas del sistema

### Administración (`vitalcare_administracion`)
- `UsuarioSistema` - Usuarios del sistema
- `Administrador` - Admin principal y subadmins

## ⚠️ Importante

### NO Ejecutar Migraciones

Las tablas ya existen en PostgreSQL. **NO ejecutes:**
```bash
# ❌ NO HACER
python manage.py makemigrations
python manage.py migrate
```

Los modelos están configurados con `managed = False`, lo que significa que Django solo los usa para consultas, no para crear/modificar tablas.

### Esquemas de PostgreSQL

La configuración usa `search_path` para acceder a múltiples esquemas:
```python
'options': '-c search_path=historia_clinica,vitalcare_monitoreo,vitalcare_administracion,public'
```

Esto permite que Django acceda a tablas en diferentes esquemas sin necesidad de especificar el esquema en cada consulta.

## 🔧 Solución de Problemas

### Error: "relation does not exist"
- Verifica que las tablas existan en PostgreSQL
- Confirma que los nombres de las tablas coincidan con `db_table` en los modelos
- Verifica que el `search_path` incluya todos los esquemas

### Error de Conexión
- Verifica que PostgreSQL esté corriendo: `pg_ctl status`
- Confirma las credenciales en `.env`
- Verifica que el usuario tenga permisos en la base de datos

### Error: "column does not exist"
- Los nombres de columnas en los modelos deben coincidir exactamente con PostgreSQL
- Verifica con: `\d nombre_tabla` en psql

## 📚 Documentación Adicional

Ver `CONFIGURACION_POSTGRESQL.md` para detalles completos de la configuración.

## 🤝 Soporte

Para problemas o preguntas sobre la configuración, verifica:
1. Los logs de PostgreSQL
2. Los logs del servidor Django
3. La documentación oficial de Django con PostgreSQL
