# Configuración de Conexión PostgreSQL - VitalCare

## Base de Datos Existente: `db_VitalCare`

### Esquemas Configurados

La base de datos está organizada en tres esquemas principales:

1. **historia_clinica** - Gestión de pacientes y atención médica
2. **vitalcare_monitoreo** - Datos de dispositivos wearables
3. **vitalcare_administracion** - Usuarios y administradores del sistema

## Configuración Completada

### 1. Settings Django (`vitalcare/settings.py`)

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': config('DB_NAME', default='db_VitalCare'),
        'USER': config('DB_USER', default='postgres'),
        'PASSWORD': config('DB_PASSWORD', default='postgres'),
        'HOST': config('DB_HOST', default='localhost'),
        'PORT': config('DB_PORT', default='5432'),
        'OPTIONS': {
            'options': '-c search_path=historia_clinica,vitalcare_monitoreo,vitalcare_administracion,public'
        },
    }
}
```

### 2. Apps Django Configuradas

#### `apps.historia_clinica`
- **Modelos**: `Paciente`, `ProfesionalSalud`, `Encuentro`
- **Esquema**: `historia_clinica`
- **Endpoints**: `/api/historia-clinica/`

#### `apps.monitoring`
- **Modelos**: `DispositivoWearable`, `DatosWearable`
- **Esquema**: `vitalcare_monitoreo`
- **Endpoints**: `/api/monitoring/`

#### `apps.admin_manager`
- **Modelos**: `UsuarioSistema`, `Administrador`
- **Esquema**: `vitalcare_administracion`
- **Endpoints**: `/api/admin/`

#### `apps.alerts`
- **Modelos**: `AlertaAutomatica`
- **Esquema**: `vitalcare_monitoreo`
- **Endpoints**: `/api/alerts/`

## Modelos con `managed = False`

Todos los nuevos modelos usan `managed = False` en la clase Meta, lo que significa:
- Django **NO** creará ni modificará las tablas
- Las tablas ya existen en PostgreSQL
- Django solo las usará para consultas

## Variables de Entorno

Crea un archivo `.env` en `backend/` basado en `.env.example`:

```bash
DB_NAME=db_VitalCare
DB_USER=postgres
DB_PASSWORD=tu_password_real
DB_HOST=localhost
DB_PORT=5432
```

## Endpoints API REST Disponibles

### Historia Clínica
- `GET/POST /api/historia-clinica/pacientes/`
- `GET/PUT/DELETE /api/historia-clinica/pacientes/{id}/`
- `GET/POST /api/historia-clinica/profesionales/`
- `GET/POST /api/historia-clinica/encuentros/`

### Monitoreo
- `GET/POST /api/monitoring/dispositivos/`
- `GET /api/monitoring/dispositivos/{id}/ultimos_datos/`
- `GET/POST /api/monitoring/datos/`
- `GET /api/monitoring/datos/tiempo_real/`

### Administración
- `GET/POST /api/admin/usuarios/`
- `POST /api/admin/usuarios/{id}/desbloquear/`
- `GET/POST /api/admin/administradores/`
- `GET /api/admin/administradores/{id}/subadministradores/`

### Alertas
- `GET/POST /api/alerts/alertas/`
- `GET /api/alerts/alertas/criticas_pendientes/`
- `GET /api/alerts/alertas/sin_asignar/`
- `POST /api/alerts/alertas/{id}/asignar_especialista/`
- `POST /api/alerts/alertas/{id}/resolver/`

## Próximos Pasos

1. **Crear archivo `.env`** con tus credenciales reales
2. **Verificar conexión** a PostgreSQL:
   ```bash
   python manage.py dbshell
   ```
3. **NO ejecutar migraciones** (las tablas ya existen):
   ```bash
   # NO HACER: python manage.py migrate
   ```
4. **Probar las APIs**:
   ```bash
   python manage.py runserver
   ```
5. **Verificar en Django Admin**:
   - Crear superusuario: `python manage.py createsuperuser`
   - Acceder a: `http://localhost:8000/admin/`

## Modelos Legacy

Se mantienen los modelos antiguos por compatibilidad:
- `PatientData` en monitoring
- `MainAdmin`, `SubAdmin` en admin_manager
- `Alert` en alerts

**Usar los nuevos modelos para desarrollo futuro**.

## Relaciones Entre Esquemas

Los modelos están conectados entre sí:
- `DatosWearable` → `Paciente` (historia_clinica)
- `AlertaAutomatica` → `Paciente`, `DispositivoWearable`, `Specialist`
- `Administrador` → `UsuarioSistema`

Django maneja las relaciones ForeignKey entre esquemas automáticamente.
