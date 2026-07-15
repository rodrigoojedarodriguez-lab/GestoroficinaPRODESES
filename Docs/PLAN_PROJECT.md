# Plan de desarrollo por fases

## Nombre del proyecto
Gestor de bitácoras en trámite ante la SEMARNAT para oficina interna.

## Objetivo general
Desarrollar una aplicación web en Python con FastAPI para administrar bitácoras por cliente, permitiendo capturar y visualizar la información principal de cada trámite y controlar su estado mediante un botón visual:

- `Verde`: en trámite
- `Rojo`: finalizado

La aplicación deberá quedar lista para desplegarse en Render.

## Alcance funcional inicial
La primera versión del sistema deberá permitir:

- Registrar clientes con los siguientes campos:
  - Nombre del cliente
  - Bitácora
  - Clave del proyecto
  - Estado del trámite
- Mostrar los registros en una tabla.
- Cambiar el estado del trámite con un botón visual en color verde o rojo.
- Persistir la información en una base de datos.
- Desplegar la aplicación en Render para acceso en línea.

## Fase 1. Análisis y definición del producto
### Objetivo
Traducir la idea de negocio en requerimientos claros antes de empezar a programar.

### Actividades
- Definir el flujo principal de uso:
  - Alta de cliente y trámite
  - Consulta de registros
  - Cambio de estado del trámite
- Confirmar reglas básicas del sistema:
  - Un registro representa una bitácora asociada a un cliente
  - El estado solo tendrá dos valores: `en trámite` y `finalizado`
- Definir si la aplicación será solo de uso interno y sin autenticación en la primera versión.
- Acordar nombres funcionales del proyecto y de la interfaz.

### Entregables
- Lista de requerimientos funcionales.
- Lista de requerimientos no funcionales.
- Boceto simple de la tabla principal.

### Criterio de aceptación
- Existe una definición clara de qué se capturará, cómo se mostrará y cómo se cambiará el estado.

## Fase 2. Diseño técnico y estructura base
### Objetivo
Preparar la arquitectura inicial del proyecto en FastAPI.

### Actividades
- Organizar el proyecto con una estructura como esta:

```text
/
|-- main.py
|-- requirements.txt
|-- render.yaml
|-- templates/
|-- static/
|-- app/
|   |-- routes/
|   |-- models/
|   |-- schemas/
|   |-- services/
|   |-- database.py
```

- Definir el stack inicial:
  - `FastAPI` para backend
  - `Jinja2` para renderizar HTML
  - `SQLAlchemy` para base de datos
  - `SQLite` para desarrollo local
  - `PostgreSQL` para producción en Render
- Separar responsabilidades entre rutas, modelos y plantillas.

### Entregables
- Estructura base del proyecto.
- Configuración inicial de dependencias.

### Criterio de aceptación
- El proyecto puede arrancar localmente con FastAPI y una página principal funcionando.

## Fase 3. Modelo de datos
### Objetivo
Definir cómo se almacenará la información de las bitácoras.

### Actividades
- Crear una tabla principal, por ejemplo `bitacoras`.
- Definir campos mínimos:
  - `id`
  - `nombre_cliente`
  - `bitacora`
  - `clave_proyecto`
  - `estado`
  - `created_at`
  - `updated_at`
- Definir el campo `estado` como booleano o enum:
  - `true` o `en_tramite`
  - `false` o `finalizado`
- Configurar conexión a base de datos usando variables de entorno.

### Entregables
- Modelo de base de datos.
- Script o configuración de creación de tablas.

### Criterio de aceptación
- Los registros pueden guardarse y recuperarse correctamente desde la base de datos.

## Fase 4. Desarrollo del CRUD básico
### Objetivo
Construir la funcionalidad principal del sistema.

### Actividades
- Implementar formulario para registrar una nueva bitácora.
- Implementar vista principal con tabla de registros.
- Mostrar columnas:
  - Nombre del cliente
  - Bitácora
  - Clave del proyecto
  - Estado
- Implementar acción para cambiar el estado con un botón:
  - Botón verde si está en trámite
  - Botón rojo si está finalizado
- Permitir edición básica de registros si se requiere en la primera versión.
- Permitir eliminación solo si el negocio lo necesita.

### Entregables
- Endpoints FastAPI para alta, listado y cambio de estado.
- Plantilla HTML funcional con tabla y botón de estado.

### Criterio de aceptación
- El usuario puede capturar registros y cambiar visualmente su estado desde la interfaz.

## Fase 5. Interfaz de usuario
### Objetivo
Crear una interfaz simple, clara y funcional para uso de oficina.

### Actividades
- Diseñar una vista principal con:
  - Formulario de captura
  - Tabla de resultados
  - Botones de acción
- Aplicar estilos básicos con CSS para mejorar legibilidad.
- Resaltar visualmente el estado:
  - Verde para trámites activos
  - Rojo para trámites finalizados
- Asegurar visualización correcta en escritorio.

### Entregables
- Plantilla HTML final inicial.
- Hoja de estilos CSS.

### Criterio de aceptación
- La interfaz permite entender el estado de cada trámite de forma inmediata.

## Fase 6. Validaciones y calidad
### Objetivo
Garantizar que la aplicación funcione de manera estable.

### Actividades
- Validar que los campos obligatorios no queden vacíos.
- Validar longitud y formato de textos.
- Manejar errores de creación o actualización de registros.
- Agregar pruebas básicas:
  - Alta de registros
  - Listado
  - Cambio de estado
- Verificar funcionamiento local antes del despliegue.

### Entregables
- Validaciones en backend.
- Casos de prueba básicos.

### Criterio de aceptación
- La aplicación evita registros inválidos y responde correctamente ante errores comunes.

## Fase 7. Preparación para despliegue en Render
### Objetivo
Dejar la aplicación lista para producción.

### Actividades
- Ajustar `requirements.txt` con dependencias definitivas.
- Configurar `render.yaml`.
- Configurar variables de entorno:
  - `DATABASE_URL`
  - `PORT`
  - `ENVIRONMENT`
- Adaptar la aplicación para usar PostgreSQL en producción.
- Definir comando de arranque con Uvicorn o Gunicorn.

### Entregables
- Configuración completa para despliegue.
- Aplicación compatible con entorno Render.

### Criterio de aceptación
- La aplicación puede construirse y arrancar correctamente en Render.

## Fase 8. Despliegue y validación final
### Objetivo
Publicar la aplicación y validar que funcione en línea.

### Actividades
- Crear el servicio web en Render.
- Conectar el repositorio.
- Configurar base de datos PostgreSQL en Render si se utilizará persistencia productiva.
- Ejecutar despliegue inicial.
- Validar:
  - Acceso a la página principal
  - Alta de registros
  - Cambio de estado
  - Persistencia de datos

### Entregables
- URL pública de la aplicación.
- Versión inicial operativa.

### Criterio de aceptación
- El sistema está disponible en línea y cumple con el flujo principal del negocio.

## Recomendación de MVP
Para una primera entrega rápida, el MVP debería incluir únicamente:

- Alta de registros
- Tabla de visualización
- Botón de cambio de estado verde/rojo
- Base de datos
- Despliegue en Render

Esto permitirá tener una versión usable pronto y dejar para una segunda etapa funciones como búsqueda, filtros, edición avanzada, autenticación y exportación.

## Posibles fases futuras
- Búsqueda por cliente o clave de proyecto.
- Filtros por estado.
- Ordenamiento de registros.
- Historial de cambios.
- Usuarios y contraseñas.
- Exportación a Excel o PDF.
- Panel con métricas de trámites activos y finalizados.

## Riesgos y consideraciones
- Si se usa solo memoria o archivos planos, la información puede perderse al reiniciar el servicio.
- Render requiere una estrategia clara de persistencia, por lo que se recomienda PostgreSQL para producción.
- Si la aplicación será usada por varias personas, en fases futuras convendrá agregar autenticación y control de acceso.

## Resultado esperado del proyecto
Una aplicación web en FastAPI, simple y funcional, donde la oficina pueda registrar clientes y sus bitácoras SEMARNAT, verlas en una tabla y cambiar su estado de trámite de manera visual, con despliegue final en Render.
