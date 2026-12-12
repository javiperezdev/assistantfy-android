# Planning Poker — Assistantfy

Votos de Raúl: recibidos el 12/12/2026. Votos de Javi: estimados a petición de Javi, no emitidos. Puntos finales propuestos (máximo de ambos), pendientes de consenso; el aspecto a debatir no es un acta de discusión.

| ID | Historia | Prioridad | Raúl (real) | Javi (estimado) | Propuesta final | Aspecto a debatir |
| --- | --- | --- | --- | --- | --- | --- |
| HU-01 | Preparar la base del proyecto | Must | 2 | 2 | 2 | Estructura y arranque comunes. |
| HU-02 | Iniciar y cerrar sesión | Must | 8 | 5 | 8 | Autenticación delegada a Supabase; persistencia Android. |
| HU-03 | Que solo yo vea los datos de mi negocio | Must | 5 | 8 | 8 | Aislamiento y pruebas negativas. |
| HU-04 | Configurar los datos del negocio | Must | 5 | 3 | 5 | Validación y persistencia. |
| HU-05 | Gestionar los servicios | Must | 8 | 5 | 8 | CRUD y desactivación. |
| HU-06 | Gestionar trabajadores y sus servicios | Must | 5 | 8 | 8 | Relaciones trabajador-servicio. |
| HU-07 | Configurar los horarios | Must | 3 | 8 | 8 | Franjas, cierres, solapes; repetir ronda. |
| HU-08 | Consultar la agenda de citas | Must | 5 | 5 | 5 | Consulta, filtros y estados. |
| HU-09 | Crear una cita a mano | Must | 5 | 8 | 8 | Disponibilidad y concurrencia. |
| HU-10 | Cambiar el estado de una cita | Must | 3 | 5 | 5 | Transiciones y liberación de huecos. |
| HU-11 | Reservar una cita por WhatsApp | Must | 8 | 13 | 13 | Webhook, agente y confirmación. |
| HU-12 | Cancelar mi cita por WhatsApp | Must | 8 | 5 | 8 | Identificar cliente y cita. |
| HU-13 | Consultar servicios y huecos libres por WhatsApp | Must | 13 | 8 | 13 | Servicios activos y huecos reales. |
| HU-14 | Usar la app en mi móvil con el sistema desplegado | Must | 13 | 8 | 13 | HTTPS, seguridad, APK y demo. |
| HU-15 | Que el asistente me hable en mi idioma | Should | 8 | 5 | 8 | Detección y consistencia ES/EN. |
| HU-16 | Recuperar mi contraseña | Should | 5 | 3 | 5 | Supabase y recuperación. |
| HU-17 | Ver si mi WhatsApp está conectado | Should | 5 | 3 | 5 | Estado de integración sin secretos. |

Total: Raúl 109 SP, Javi estimado 102 SP, propuesta 130 SP. HU-01 ya realizada; HU-07 requiere segunda ronda (3 frente a 8). Los puntos miden complejidad relativa, no horas.
