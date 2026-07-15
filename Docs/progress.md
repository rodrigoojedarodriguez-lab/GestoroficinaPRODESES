# Progreso del proyecto

## Estado actual
Fase completada: `Fase 3. Modelo de datos`

## Cambios aplicados
- Se creo el modelo `Bitacora` con la tabla `bitacoras`.
- Se definieron los campos `id`, `nombre_cliente`, `bitacora`, `clave_proyecto`, `estado`, `created_at` y `updated_at`.
- Se definio `estado` como booleano con valor por defecto `True` para representar `en tramite`.
- Se habilito la creacion automatica de tablas al iniciar la aplicacion.
- Se agregaron esquema base y servicios iniciales para crear y listar bitacoras desde la capa de aplicacion.
- Se agrego `.env.example` con la configuracion esperada de variables de entorno.
- Se verifico persistencia local usando SQLite para guardar y recuperar registros.

## Archivos generados o actualizados
- `app/main.py`
- `app/database.py`
- `app/models/bitacora.py`
- `app/models/__init__.py`
- `app/schemas/bitacora.py`
- `app/services/bitacoras.py`
- `.env.example`
- `Docs/progress.md`

## Siguiente fase
`Fase 4. Desarrollo del CRUD basico`

## Nota para la siguiente iteracion
La siguiente tarea debe implementar alta, listado y cambio de estado desde endpoints FastAPI y conectarlos con una plantilla HTML funcional.
