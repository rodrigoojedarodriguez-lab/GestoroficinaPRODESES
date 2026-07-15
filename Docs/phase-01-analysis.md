# Fase 1. Analisis y definicion del producto

## Nombre funcional del proyecto
Gestor de Bitacoras SEMARNAT

## Proposito
Aplicacion web interna para registrar y dar seguimiento a bitacoras de tramites SEMARNAT por cliente, con visualizacion rapida del estado del tramite.

## Alcance acordado para la primera version
- Uso interno de oficina.
- Sin autenticacion en la primera version.
- Un registro representa una bitacora asociada a un cliente.
- El estado del tramite solo puede ser `en tramite` o `finalizado`.

## Flujo principal de uso
1. La persona usuaria abre la pagina principal.
2. Captura un nuevo registro con nombre del cliente, bitacora y clave del proyecto.
3. Guarda el registro en la base de datos.
4. Visualiza todos los registros en una tabla principal.
5. Cambia el estado del tramite desde un boton visual.
6. El sistema actualiza el estado y refresca la tabla con el nuevo color.

## Requerimientos funcionales
- RF-01: El sistema debe permitir registrar una bitacora asociada a un cliente.
- RF-02: Cada registro debe capturar `nombre_cliente`, `bitacora`, `clave_proyecto` y `estado`.
- RF-03: El sistema debe asignar por defecto el estado `en tramite` al crear un registro nuevo.
- RF-04: El sistema debe mostrar los registros en una tabla principal.
- RF-05: La tabla debe mostrar como minimo nombre del cliente, bitacora, clave del proyecto y estado.
- RF-06: El sistema debe permitir cambiar el estado del tramite desde la vista principal.
- RF-07: El estado debe mostrarse con un boton visual verde para `en tramite`.
- RF-08: El estado debe mostrarse con un boton visual rojo para `finalizado`.
- RF-09: La informacion debe persistirse en base de datos.
- RF-10: La aplicacion debe poder desplegarse en Render.

## Requerimientos no funcionales
- RNF-01: La interfaz debe ser simple y clara para personal administrativo.
- RNF-02: La aplicacion debe funcionar correctamente en navegadores modernos de escritorio.
- RNF-03: La respuesta del sistema para operaciones basicas debe ser rapida en cargas normales de oficina.
- RNF-04: La estructura del proyecto debe permitir mantenimiento y crecimiento por fases.
- RNF-05: La configuracion debe soportar SQLite en desarrollo y PostgreSQL en produccion.
- RNF-06: La aplicacion debe manejar validaciones basicas para evitar registros incompletos.
- RNF-07: El despliegue debe ser compatible con Render.

## Reglas de negocio iniciales
- RB-01: Un cliente puede tener uno o varios registros de bitacora si el negocio lo requiere.
- RB-02: El estado del tramite solo admite dos valores validos.
- RB-03: El cambio de estado debe poder ejecutarse desde la tabla principal sin navegar a otra pantalla.
- RB-04: La primera version no requiere usuarios, roles ni permisos.

## Boceto simple de la tabla principal
```text
+----+----------------------+----------------------+------------------+------------------+
| ID | Nombre del cliente   | Bitacora             | Clave proyecto   | Estado           |
+----+----------------------+----------------------+------------------+------------------+
| 1  | Cliente Ejemplo SA   | Bitacora 2026-001    | PROY-SEM-001     | [EN TRAMITE]     |
| 2  | Ambiental del Sur    | Bitacora 2026-002    | PROY-SEM-002     | [FINALIZADO]     |
+----+----------------------+----------------------+------------------+------------------+
```

## Pantalla principal esperada
- Formulario superior para alta de registros.
- Tabla central con todos los tramites.
- Boton de estado por cada fila.
- Mensajes breves de confirmacion o error.

## Criterio de cierre de la fase
La fase se considera completada porque ya esta definido que se captura, como se muestra y como se cambia el estado del tramite.
